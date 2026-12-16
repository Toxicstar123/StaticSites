class HTMLNode:
    def __init__(self, tag: str | None = None, value: str | None = None, children: list["HTMLNode"] | None = None, props: dict | None = None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self) -> None:
        raise NotImplementedError

    def props_to_html(self) -> str | None:
        props_out = ""
        if self.props:
            for k in self.props:
                props_out += f' {k}="{self.props[k]}"'
            return props_out
        else:
            return None

    # The __repr__() function is called when you 
    # try to print an object of this class
    # Can also directly call repr() which does not return None
    def __repr__(self):
        return f'HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})'


class LeafNode(HTMLNode):
    def __init__(self, value: str, tag: str | None = None, props: dict | None = None):
        super().__init__(tag=tag, value=value, props=props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("Value must be a string!")
        if not self.tag:
            return f"{self.value}"
        elif not self.props:
            return f"<{self.tag}>{self.value}</{self.tag}>"
        else:
            props = self.props_to_html()
            return f'<{self.tag}{props}>{self.value}</{self.tag}>'

    def __repr__(self):
        return f'LeafNode({self.tag}, {self.value}, {self.props})'


class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list[HTMLNode], props: dict | None = None):
        super().__init__(tag=tag, children=children, props=props)

    def to_html(self) -> str:
        if not self.tag:
            raise ValueError("ParentNode must have a valid tag component")
        elif not self.children:
            raise ValueError("ParentNode must have at least 1 child node")
        else:
            # Recursively call to_html() on children if ParentNode,
            # if LeafNode, use to_html() of LeafNode
            if self.props:
                props = self.props_to_html()
                tot = f'<{self.tag}{props}>'
            else:
                tot = f'<{self.tag}>'
            for child in self.children:
                tot += child.to_html()
            return tot + f'</{self.tag}>'

    def __repr__(self):
        return f'ParentNode({self.tag}, {self.children}, {self.props})'