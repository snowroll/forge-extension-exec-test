# Forge Extension Execution Test

This is a harmless test extension for Stable Diffusion WebUI Forge.

It does not run shell commands, access models, make network requests, or read sensitive files. It only writes marker files inside its own extension directory:

- `install_executed.txt`: written by `install.py` during extension installation.
- `import_executed.txt`: written when Forge imports the runtime script.
- `process_executed.txt`: written when the test script runs during image generation.

## Manual installation

Copy this directory into Forge's `extensions/` directory and restart Forge:

```text
<Forge>/extensions/forge-extension-exec-test/
```

Manual copying tests runtime script import and generation. It does not invoke `install.py`.

## Testing the installer

Install this extension through Forge's `Extensions -> Install from URL` using the URL of this repository. After installation, inspect this directory for `install_executed.txt`, then restart Forge and check the other marker files.

The extension also adds a `Forge Extension Execution Test` script panel to txt2img/img2img. Enable it and generate one image to create `process_executed.txt`.
