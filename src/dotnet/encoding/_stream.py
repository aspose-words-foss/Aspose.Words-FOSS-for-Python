import copy


class StreamState:

    def __init__(self):
        self.leftover = b""
        self.units = []
        self.mode = {}
        self.flush = True

    def copy(self):
        other = StreamState.__new__(StreamState)
        other.leftover = self.leftover
        other.units = list(self.units)
        other.mode = copy.deepcopy(self.mode) if self.mode else {}
        other.flush = self.flush
        return other


def begin(data, start, end, state):
    if state is None or not state.leftover:
        return data, start, start, end
    work = state.leftover + bytes(data[start:end])
    origin = len(state.leftover)
    state.leftover = b""
    return work, origin, 0, len(work)


def hold(state, data, i, end):
    if state is None or state.flush:
        return False
    state.leftover = bytes(data[i:end])
    return True


def begin_units(units, start, end, state):
    if state is None or not state.units:
        return units, start, start, end
    work = state.units + list(units[start:end])
    origin = len(state.units)
    state.units = []
    return work, origin, 0, len(work)


def hold_units(state, units, i, end):
    if state is None or state.flush:
        return False
    state.units = list(units[i:end])
    return True


def flushing(state):
    return state is None or state.flush
