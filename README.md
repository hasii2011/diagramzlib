[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/hasii2011/diagramzlib/graphs/commit-activity)
[![CI](https://github.com/hasii2011/diagramzlib/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/hasii2011/diagramzlib/actions/workflows/ci.yml)
[![PyPI version](https://badge.fury.io/py/diagramzlib.svg)](https://badge.fury.io/py/diagramzlib)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](LICENSE)
[![Made with Python](https://img.shields.io/badge/Made%20with-Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![GitHub Copilot: No](https://img.shields.io/badge/GitHub_Copilot-No-red?logo=github&style=flat-square)](https://github.com/hasii2011/code-ally-basic/wiki/GitHub-Copilot)


# Introduction

A python console script and library to compress and decompress XML files usable by [Pyut](https://github.com/hasii2011/PyUt) (`.put`) and [umldiagrammer](https://github.com/hasii2011/umldiagrammer) (`.udt`) projects.

# Overview

`diagramzlib` provides a unified command line interface with subcommands to compress and decompress diagram files.

```
Usage: diagramzlib [OPTIONS] COMMAND [ARGS]...

  Diagram XML compressor and decompressor CLI for Pyut and umldiagrammer.

Options:
  --version  Show the version and exit.
  --help     Show this message and exit.

Commands:
  compress    Compress an XML file into a .put or .udt diagram file.
  decompress  Decompress a .put or .udt diagram file to XML.
```

### Decompressing

Auto-detects `.put` or `.udt` files and writes to a matching `.xml` file:

```bash
diagramzlib decompress -i TestFileV10.put
```

causes `diagramzlib` to write `TestFileV10.xml`.

Similarly:

```bash
diagramzlib decompress -i EmptyDiagramsProject.udt
```

causes `diagramzlib` to write `EmptyDiagramsProject.xml`.

You can also specify an explicit output file:

```bash
diagramzlib decompress -i EmptyDiagramsProject.udt -o CustomOutput.xml
```

### Compressing

To compress XML back into a diagram format:

```bash
# Compresses to .put (default format):
diagramzlib compress -i TestFileV10.xml

# Compresses to .udt format:
diagramzlib compress -i EmptyDiagramsProject.xml -f udt
```

# Installation

```bash
pip install diagramzlib
```

___

Written by <a href="mailto:email@humberto.a.sanchez.ii@gmail.com?subject=Hello Humberto">Humberto A. Sanchez II</a>  (C) 2026
