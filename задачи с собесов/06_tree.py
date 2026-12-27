class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = self.right = None


class Codec:
    def serialize(self, root):
        tokens = []
        stack = [root]
        while stack:
            node = stack.pop()
            if node is None:
                tokens.append("#")
            else:
                tokens.append(str(node.val))
                # Левый потомок должен выйти из стека первым.
                stack.append(node.right)
                stack.append(node.left)
        return ",".join(tokens)

    def deserialize(self, data):
        tokens = iter(data.split(","))
        first = next(tokens)
        if first == "#":
            return None
        root = TreeNode(int(first))
        # Каждая пара указывает, какое место заполняет очередной токен.
        stack = [(root, "right"), (root, "left")]
        for token in tokens:
            parent, side = stack.pop()
            if token == "#":
                continue
            node = TreeNode(int(token))
            if side == "left":
                parent.left = node
            else:
                parent.right = node
            stack.append((node, "right"))
            stack.append((node, "left"))
        return root


if __name__ == "__main__":
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.right.left = TreeNode(4)
    root.right.right = TreeNode(5)
    codec = Codec()
    data = codec.serialize(root)
    print(data)
    assert codec.serialize(codec.deserialize(data)) == data
