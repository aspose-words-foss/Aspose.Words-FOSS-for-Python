"""Open blocks of the Markdown tree: each container lists its children that are open or have an open block inside."""


def opened(block) -> None:
    """Lists a block that has just become open (itself or inside) in its parents."""
    parent = block._Block__parent
    while parent is not None:
        listed = parent._open_children
        first = not listed and not parent._Block__is_opened
        if not listed or parent._ContainerBlock__child_blocks[-1] is block:
            listed.append(block)
        else:
            place, i = block.index, len(listed)
            while i > 0 and listed[i - 1].index > place:
                i -= 1
            listed.insert(i, block)
        if not first:
            return
        block, parent = parent, parent._Block__parent


def closed(block) -> None:
    """Drops a block with nothing open left from the lists of its parents."""
    parent = block._Block__parent
    while parent is not None:
        listed = parent._open_children
        if listed[-1] is block:
            listed.pop()
        else:
            listed.remove(block)
        if listed or parent._Block__is_opened:
            return
        block, parent = parent, parent._Block__parent
