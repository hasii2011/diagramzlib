from pathlib import Path
from zlib import decompress

from click import echo as clickEcho
from click import format_filename
from click import secho as clickSEcho

DEFAULT_INPUT_SUFFIX: str = '.put'
OUTPUT_SUFFIX: str = '.xml'
SUPPORTED_INPUT_SUFFIXES: tuple[str, ...] = ('.put', '.udt')


class DiagramDecompressor:
    """
    Decompresses zlib-compressed diagram files (.put, .udt) into XML.
    """

    def __init__(self, inputFileName: str, outputFileName: str | None = None):
        inputPath: Path = Path(inputFileName)
        detectedSuffix: str = inputPath.suffix

        if detectedSuffix in SUPPORTED_INPUT_SUFFIXES:
            self._inputFileName: str = inputFileName
            self._effectiveSuffix: str = detectedSuffix
        else:
            if len(detectedSuffix) > 0:
                self._inputFileName = inputFileName
                self._effectiveSuffix = detectedSuffix
            else:
                self._inputFileName = f'{inputFileName}{DEFAULT_INPUT_SUFFIX}'
                self._effectiveSuffix = DEFAULT_INPUT_SUFFIX

        if outputFileName is None:
            clickSEcho('Using input file name as base for output file name', bold=True)
            baseName: str = inputPath.stem
            self._outputFileName: str = f'{baseName}{OUTPUT_SUFFIX}'
        else:
            if OUTPUT_SUFFIX in outputFileName:
                self._outputFileName = outputFileName
            else:
                self._outputFileName = f'{outputFileName}{OUTPUT_SUFFIX}'

    @property
    def inputFileName(self) -> str:
        return self._inputFileName

    @property
    def outputFileName(self) -> str:
        return self._outputFileName

    def decompress(self):
        try:
            with open(self._inputFileName, 'rb') as inputFile:
                clickEcho(f'Inflating: {format_filename(self._inputFileName)}')
                compressedData: bytes = inputFile.read()

                clickEcho(f'Bytes read: {len(compressedData)}')
                xmlBytes: bytes = decompress(compressedData)
                xmlString: str = xmlBytes.decode()

                clickEcho(f'Writing {len(xmlString)} bytes to {format_filename(self._outputFileName)}')
                with open(self._outputFileName, 'w') as outputFile:
                    outputFile.write(xmlString)
        except (ValueError, Exception) as exceptionError:
            clickEcho(f'Error:  {exceptionError}')
