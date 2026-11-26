from os import remove
from os.path import exists
from pathlib import Path
from unittest import TestCase
from unittest import main

from click.testing import CliRunner
from click.testing import Result

from diagramzlib.cli import cli
from diagramzlib.compressor import DiagramCompressor
from diagramzlib.decompressor import DiagramDecompressor


class TestDiagramZlib(TestCase):

    def setUp(self):
        self._testDataDir: Path = Path(__file__).parent / 'testdata'

    def tearDown(self):
        tempFiles: tuple[str, ...] = (
            str(self._testDataDir / 'tempOutput.xml'),
            str(self._testDataDir / 'tempOutput.put'),
            str(self._testDataDir / 'tempOutput.udt'),
        )
        for tempFile in tempFiles:
            if exists(tempFile):
                remove(tempFile)

    def testDecompressPutFile(self):
        inputFile: str = str(self._testDataDir / 'TestFileV10.put')
        outputFile: str = str(self._testDataDir / 'tempOutput.xml')

        decompressor: DiagramDecompressor = DiagramDecompressor(inputFileName=inputFile, outputFileName=outputFile)
        decompressor.decompress()

        self.assertTrue(exists(outputFile))
        with open(outputFile, 'r') as openedFile:
            content: str = openedFile.read()
        self.assertIn('<?xml', content)

    def testDecompressUdtFile(self):
        inputFile: str = str(self._testDataDir / 'EmptyDiagramsProject.udt')
        outputFile: str = str(self._testDataDir / 'tempOutput.xml')

        decompressor: DiagramDecompressor = DiagramDecompressor(inputFileName=inputFile, outputFileName=outputFile)
        decompressor.decompress()

        self.assertTrue(exists(outputFile))
        with open(outputFile, 'r') as openedFile:
            content: str = openedFile.read()
        self.assertIn('<?xml', content)
        self.assertIn('UmlProject', content)

    def testRoundTripUdt(self):
        xmlInput: str = str(self._testDataDir / 'ManyLinks.xml')
        udtOutput: str = str(self._testDataDir / 'tempOutput.udt')
        roundTripXml: str = str(self._testDataDir / 'tempOutput.xml')

        compressor: DiagramCompressor = DiagramCompressor(inputFileName=xmlInput, outputFileName=udtOutput, targetFormat='udt')
        compressor.compress()
        self.assertTrue(exists(udtOutput))

        decompressor: DiagramDecompressor = DiagramDecompressor(inputFileName=udtOutput, outputFileName=roundTripXml)
        decompressor.decompress()
        self.assertTrue(exists(roundTripXml))

        with open(xmlInput, 'r') as originalFile:
            originalText: str = originalFile.read()
        with open(roundTripXml, 'r') as roundTripFile:
            roundTripText: str = roundTripFile.read()

        self.assertEqual(originalText, roundTripText)

    def testRoundTripPut(self):
        xmlInput: str = str(self._testDataDir / 'TestFileV10.xml')
        putOutput: str = str(self._testDataDir / 'tempOutput.put')
        roundTripXml: str = str(self._testDataDir / 'tempOutput.xml')

        compressor: DiagramCompressor = DiagramCompressor(inputFileName=xmlInput, outputFileName=putOutput, targetFormat='put')
        compressor.compress()
        self.assertTrue(exists(putOutput))

        decompressor: DiagramDecompressor = DiagramDecompressor(inputFileName=putOutput, outputFileName=roundTripXml)
        decompressor.decompress()
        self.assertTrue(exists(roundTripXml))

        with open(xmlInput, 'r') as originalFile:
            originalText: str = originalFile.read()
        with open(roundTripXml, 'r') as roundTripFile:
            roundTripText: str = roundTripFile.read()

        self.assertEqual(originalText, roundTripText)

    def testCliDecompress(self):
        runner: CliRunner = CliRunner()
        inputFile: str = str(self._testDataDir / 'TestFileV10.put')
        outputFile: str = str(self._testDataDir / 'tempOutput.xml')

        result: Result = runner.invoke(cli, ['decompress', '-i', inputFile, '-o', outputFile])
        self.assertEqual(0, result.exit_code)
        self.assertTrue(exists(outputFile))

    def testCliCompressDefaultUdt(self):
        runner: CliRunner = CliRunner()
        xmlInput: str = str(self._testDataDir / 'TestFileV10.xml')
        udtOutput: str = str(self._testDataDir / 'tempOutput.udt')

        result: Result = runner.invoke(cli, ['compress', '-i', xmlInput, '-o', udtOutput])
        self.assertEqual(0, result.exit_code)
        self.assertTrue(exists(udtOutput))

    def testCliCompressPut(self):
        runner: CliRunner = CliRunner()
        xmlInput: str = str(self._testDataDir / 'TestFileV10.xml')
        putOutput: str = str(self._testDataDir / 'tempOutput.put')

        result: Result = runner.invoke(cli, ['compress', '-i', xmlInput, '-o', putOutput, '-f', 'put'])
        self.assertEqual(0, result.exit_code)
        self.assertTrue(exists(putOutput))


if __name__ == '__main__':
    main()
