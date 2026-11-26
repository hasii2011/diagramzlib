from pathlib import Path
from zlib import compress
from zlib import ZLIB_VERSION

from click import ClickException
from click import echo as clickEcho
from click import secho as clickSEcho

INPUT_SUFFIX: str = '.xml'
DEFAULT_OUTPUT_SUFFIX: str = '.udt'
SUPPORTED_OUTPUT_SUFFIXES: tuple[str, ...] = ('.udt', '.put')


class DiagramCompressor:
    """
    Compresses XML files into zlib-compressed diagram files (.udt, .put).
    """

    def __init__(self, inputFileName: str, outputFileName: str | None = None, targetFormat: str = 'udt'):
        if INPUT_SUFFIX in inputFileName:
            self._inputFileName: str = inputFileName
        else:
            self._inputFileName = f'{inputFileName}{INPUT_SUFFIX}'

        targetSuffix: str = f'.{targetFormat.lstrip(".")}'
        if outputFileName is None:
            clickSEcho('Using input file name as base for output file name', bold=True)
            inputPath: Path = Path(inputFileName)
            baseName: str = inputPath.stem
            self._outputFileName: str = f'{baseName}{targetSuffix}'
        else:
            outputPath: Path = Path(outputFileName)
            if outputPath.suffix in SUPPORTED_OUTPUT_SUFFIXES:
                self._outputFileName = outputFileName
            else:
                self._outputFileName = f'{outputFileName}{targetSuffix}'

    @property
    def inputFileName(self) -> str:
        return self._inputFileName

    @property
    def outputFileName(self) -> str:
        return self._outputFileName

    def compress(self):
        try:
            clickSEcho(f'{ZLIB_VERSION=}', bold=True)
            rawXml: str = self.getRawXml(fqFileName=self._inputFileName)
            byteText: bytes = rawXml.encode()
            compressedBytes: bytes = compress(byteText)

            with open(self._outputFileName, 'wb') as binaryIO:
                binaryIO.write(compressedBytes)

        except (ValueError, Exception) as exceptionError:
            clickEcho(f'Error:  {exceptionError}')

    def getRawXml(self, fqFileName: str) -> str:
        """
        Reads an XML file and returns its raw text contents.

        Args:
            fqFileName: The file to read

        Returns:
            The contents of the file
        """
        try:
            with open(fqFileName, 'r') as xmlFile:
                xmlString: str = xmlFile.read()
        except (ValueError, Exception) as exceptionError:
            raise ClickException(f'xml open:  {exceptionError}')

        return xmlString
