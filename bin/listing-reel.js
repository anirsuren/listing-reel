#!/usr/bin/env node
/**
 * listing-reel
 *
 * Installs the listing-reel Claude Code skill into either the user-global
 * skills directory (~/.claude/skills/listing-reel/) or the current project's
 * .claude/skills/listing-reel/ directory.
 *
 * Pure file copy — no network, no build step.
 */

'use strict';

const fs = require('fs');
const path = require('path');
const os = require('os');

const NAME = 'listing-reel';
const ROOT = path.resolve(__dirname, '..');
const SRC = path.join(ROOT, 'skill');
const PKG = require(path.join(ROOT, 'package.json'));

const targetDir = (project) =>
  path.join(project ? path.join(process.cwd(), '.claude') : path.join(os.homedir(), '.claude'), 'skills', NAME);

function copyDir(src, dest) {
  fs.mkdirSync(dest, { recursive: true });
  for (const entry of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, entry.name);
    const d = path.join(dest, entry.name);
    if (entry.isDirectory()) copyDir(s, d);
    else if (entry.isFile()) fs.copyFileSync(s, d);
  }
}

function install(opts) {
  const dest = targetDir(opts.project);
  if (fs.existsSync(dest) && !opts.force) {
    console.error(
      `[${NAME}] Already installed at:\n  ${dest}\n\n` +
        `Run with --update to overwrite, or 'uninstall' first.`
    );
    process.exitCode = 1;
    return;
  }
  if (fs.existsSync(dest) && opts.force) fs.rmSync(dest, { recursive: true, force: true });
  copyDir(SRC, dest);
  console.log(`[${NAME}] Skill installed:\n  ${dest}\n`);
  console.log(`Run it in Claude Code with:  /${NAME}`);
  console.log(`Then paste a listing link + a photo of the agent.\n`);
  console.log(`Needs: Higgsfield MCP connected in Claude Code, and ffmpeg installed.`);
}

function uninstall(opts) {
  const dest = targetDir(opts.project);
  if (fs.existsSync(dest)) {
    fs.rmSync(dest, { recursive: true, force: true });
    console.log(`[${NAME}] Removed: ${dest}`);
  } else {
    console.log(`[${NAME}] Nothing to uninstall at ${dest}`);
  }
}

function help() {
  console.log(`${NAME} v${PKG.version}

Install the ${NAME} Claude Code skill.

Usage:
  npx ${NAME} <command> [flags]

Commands:
  install       Install to ~/.claude/skills/${NAME}/
  update        Install, overwriting if already present
  uninstall     Remove the skill
  where         Print the install path
  --help, -h    This message
  --version,-v  Version

Flags:
  --project     Install into ./.claude/ (this repo) instead of ~/.claude/

Skill command once installed: /${NAME}
Repo: ${PKG.homepage || 'https://github.com/anirsuren/listing-reel'}
`);
}

function main() {
  const argv = process.argv.slice(2);
  const opts = { project: argv.includes('--project'), force: argv.includes('--update') || argv.includes('--force') };
  const cmd = argv.find((a) => !a.startsWith('-')) || null;

  if (argv.includes('--version') || argv.includes('-v')) return console.log(PKG.version);
  if (argv.includes('--help') || argv.includes('-h') || cmd === null) return help();

  switch (cmd) {
    case 'install': return install(opts);
    case 'update': opts.force = true; return install(opts);
    case 'uninstall': return uninstall(opts);
    case 'where': return console.log(targetDir(opts.project));
    default: return help();
  }
}

main();
