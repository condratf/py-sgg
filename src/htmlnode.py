from functools import reduce

class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        if not self.props:
            return ""
        return "".join(f' {key}="{value}"' for key, value in self.props.items())

    def __repr__(self):
        return (
            f"HTMLNode(tag={self.tag!r}, value={self.value!r}, "
            f"children={self.children!r}, props={self.props!r})"
        )


class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag=tag, value=value, props=props)

    def to_html(self):
        if self.value is None:
            raise ValueError("Leaf nodes must have a value")
        if self.tag is None:
            return self.value
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self):
        return (
            f"LeafNode(tag={self.tag!r}, value={self.value!r}, "
            f"props={self.props!r})"
        )

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children, props=None):
        super().__init__(tag=tag, children=children, props=props)
    
    def to_html(self):
        if (self.tag is None):
            raise ValueError('no tag')
        if (self.children is None or len(self.children) < 1):
            raise ValueError('children')
        
        ch_html = ""
        for ch in self.children:
            ch_html += ch.to_html()
        
        return f"<{self.tag}{self.props_to_html()}>{ch_html}</{self.tag}>"