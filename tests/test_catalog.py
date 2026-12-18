import unittest
from unittest.mock import patch

from catalog.catalog import ToolCatalogService
from data.repository import LibraryRepository


class TestToolCatalogService(unittest.TestCase):

    def setUp(self):
        with patch.dict("os.environ", {
            "DEMO_ALICE_PASSWORD": "TestAlice123",
            "DEMO_BOB_PASSWORD": "TestBob123"
        }):
            self.repository = LibraryRepository()

        self.catalog_service = ToolCatalogService(self.repository)

    # UT-05: Retrieve an available tool
    def test_available_tool(self):
        tool = self.catalog_service.get_available_tool("T101")

        self.assertEqual(tool.tool_id, "T101")
        self.assertTrue(tool.isAvailable())

    # UT-06: Reject an unavailable tool
    def test_unavailable_tool(self):
        with self.assertRaises(RuntimeError):
            self.catalog_service.get_available_tool("T104")


if __name__ == "__main__":
    unittest.main()