class Category:
    def __init__(self, category_id: int, name: str, description: str = ""):
        self.category_id = category_id
        self.name = name
        self.description = description
        self.tools = []

    def addTool(self, tool) -> None:
        self.tools.append(tool)

    def getAvailableTools(self):
        return [tool for tool in self.tools if tool.isAvailable()]


class Tool:
    def __init__(self, tool_id: str, name: str, category: str, available: bool = True, image_url: str = ""):
        self.tool_id = tool_id
        self.name = name
        self.category = category
        self.available = available
        self.image_url = image_url

    def isAvailable(self) -> bool:
        return self.available

    def markReserved(self) -> None:
        self.available = False

    def markAvailable(self) -> None:
        self.available = True


class ToolCatalogService:
    def __init__(self, repository):
        self.repository = repository

    def list_tools(self):
        return list(self.repository.tools.values())

    def get_available_tool(self, tool_id: str) -> Tool:
        tool = self.repository.get_tool(tool_id)
        if not tool:
            raise ValueError(f"Tool ID '{tool_id}' does not exist in the catalog.")
        if not tool.isAvailable():
            raise RuntimeError(f"Tool '{tool.name}' ({tool.tool_id}) is currently checked out.")
        return tool