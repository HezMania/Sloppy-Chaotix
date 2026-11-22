"""Merge imported collision profiles into the global 256-shape table."""
NAMES = ('Collision Array (Normal).bin', 'Collision Array (Rotated).bin', 'Angle Map.bin')


def to_sonic1_angles(shapes):
    """Translate imported angles to the S1 sensor convention, preserving heights.

    S1 reserves odd values for an unspecified surface angle. Quantize real
    Crackers/Chaotix slopes to even angles (at most 1/256 turn), and let a directionless
    fully filled block keep the current floor/wall/ceiling quadrant via $FF.
    Explicit sloped full-block angles remain intentional and are preserved.
    """
    normal, rotated, angles = shapes
    result = bytearray(angles)
    full = bytes([16] * 16)
    for i, angle in enumerate(angles):
        if angle == 0 and normal[i*16:i*16+16] == rotated[i*16:i*16+16] == full:
            result[i] = 255
        elif angle != 255:
            result[i] = angle & 254
    return normal, rotated, bytes(result)


def merge(shared, imported, indices, reserved):
    def unpack(data):
        normal, rotated, angles = data
        assert len(normal) == len(rotated) == 4096 and len(angles) == 256
        return [(normal[i*16:i*16+16], rotated[i*16:i*16+16], angles[i:i+1]) for i in range(256)]
    original, source = unpack(shared), unpack(imported)
    result = list(original)
    used = set().union(*(set(data) for data in indices))
    # Index zero means no collision, regardless of its stored profile.
    remap = {0: 0}
    protected = set(reserved) | {0}
    for index in sorted(used - {0}):
        if source[index] in result[1:]:
            destination = result.index(source[index], 1)
            remap[index] = destination
            protected.add(destination)
    free = iter(i for i in range(255, 0, -1) if i not in protected)
    for index in sorted(used - remap.keys()):
        if source[index] in result[1:]:
            remap[index] = result.index(source[index], 1)
        else:
            destination = next(free, None)
            if destination is None:
                raise ValueError('Shared collision table exceeds 255 non-empty profiles')
            result[destination] = source[index]
            remap[index] = destination
    converted = [bytes(remap[i] for i in data) for data in indices]
    for before, after in zip(indices, converted):
        assert all(i == j == 0 or source[i] == result[j] for i, j in zip(before, after))
    assert all(result[i] == original[i] for i in reserved)
    packed = tuple(b''.join(shape[column] for shape in result) for column in range(3))
    return packed, converted, remap
