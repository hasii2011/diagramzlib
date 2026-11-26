from click import group
from click import option
from click import version_option

from diagramzlib import __version__ as diagramzlibVersion
from diagramzlib.compressor import DiagramCompressor
from diagramzlib.decompressor import DiagramDecompressor


@group()
@version_option(version=f'{diagramzlibVersion}', message='%(version)s')
def cli():
    """Diagram XML compressor and decompressor CLI for Pyut and umldiagrammer."""
    pass


@cli.command('decompress', help='Decompress a .put or .udt diagram file to XML.')
@option('-i', '--input-file', 'inputFile', required=True, help='The input .put or .udt file to decompress.')
@option('-o', '--output-file', 'outputFile', required=False, default=None, help='The output xml file.')
def decompressCommand(inputFile: str, outputFile: str | None):
    decompressor: DiagramDecompressor = DiagramDecompressor(inputFileName=inputFile, outputFileName=outputFile)
    decompressor.decompress()


@cli.command('compress', help='Compress an XML file into a .put or .udt diagram file.')
@option('-i', '--input-file', 'inputFile', required=True, help='The input .xml file to compress.')
@option('-o', '--output-file', 'outputFile', required=False, default=None, help='The output diagram file.')
@option('-f', '--format', 'targetFormat', default='put', type=str, help='Target format: put or udt (default: put).')
def compressCommand(inputFile: str, outputFile: str | None, targetFormat: str):
    compressor: DiagramCompressor = DiagramCompressor(inputFileName=inputFile, outputFileName=outputFile, targetFormat=targetFormat)
    compressor.compress()


if __name__ == '__main__':
    cli()
