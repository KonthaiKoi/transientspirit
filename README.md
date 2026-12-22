# Transient Spirit — Minecraft Forge 1.20.1

This repository builds the Transient Spirit mod with Java 17 and Forge 1.20.1.

## Ghost movement and entity compatibility

During the spirit state, the player uses vanilla spectator game mode for no-clip movement through blocks. The pre-death game mode is saved and restored when the spirit timer ends.

The mod also hides ghost players from the shared Minecraft targeting predicate and rejects direct `Mob#setTarget` assignments. This covers vanilla mobs and modded mobs that use Minecraft's standard entity-targeting APIs.

Some mods implement custom AI that bypasses those APIs. The existing `compat.forceClearTargets` setting provides periodic target and brain-memory cleanup for specific mod namespaces or entity IDs; its default includes `the_wonderland`. A mod that bypasses both standard targeting and this configured cleanup may need a dedicated compatibility mixin.

## Build on GitHub

Every push to `main` starts the GitHub Actions build. The workflow extracts the project source archive, applies the compatibility patch script, generates a Gradle 8.8 wrapper when needed, then runs:

```bash
./gradlew build --no-daemon --stacktrace
```

After a successful run, download the compiled mod from the workflow's **Artifacts** section:

- Artifact: `transientspirit-forge-1.20.1`
- Output: distributable JAR in `build/libs/`

You can also start a build manually from **Actions → Build Transient Spirit (Forge 1.20.1) → Run workflow**.

## Source

The complete base project source is stored in `transientspirit-source.tar.gz`. The workflow extracts it into the `transientspirit/` directory before building. The compatibility patch is maintained in `.github/scripts/apply_spirit_changes.py`.

## Runtime notes

- Minecraft: 1.20.1
- Forge: 47.3.0
- Java: 17
- Install on both client and server.
- Common configuration: `config/transientspirit-common.toml`
