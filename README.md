# Transient Spirit — Minecraft Forge 1.20.1

This repository builds the Transient Spirit mod with Java 17 and Forge 1.20.1.

## Build on GitHub

Every push to `main` starts the GitHub Actions build. The workflow extracts the project source archive, generates a Gradle 8.8 wrapper when needed, then runs:

```bash
./gradlew build --no-daemon --stacktrace
```

After a successful run, download the compiled mod from the workflow's **Artifacts** section:

- Artifact: `transientspirit-forge-1.20.1`
- Output: distributable JAR in `build/libs/`

You can also start a build manually from **Actions → Build Transient Spirit (Forge 1.20.1) → Run workflow**.

## Source

The complete project source is stored in `transientspirit-source.tar.gz`. The workflow extracts it into the `transientspirit/` directory before building.

## Runtime notes

- Minecraft: 1.20.1
- Forge: 47.3.0
- Java: 17
- Install on both client and server.
- Common configuration: `config/transientspirit-common.toml`
