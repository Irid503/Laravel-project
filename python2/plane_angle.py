import math


class Point:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y, self.z - other.z)

    def dot(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other):
        return Point(self.y * other.z - self.z * other.y,
                     self.z * other.x - self.x * other.z,
                     self.x * other.y - self.y * other.x)

    def absolute(self):
        return math.sqrt(self.dot(self))


def plane_angle(a, b, c, d):
    """Угол между плоскостями ABC и BCD в градусах."""
    ab, bc, cd = b - a, c - b, d - c
    x = ab.cross(bc)
    y = bc.cross(cd)
    cos_phi = x.dot(y) / (x.absolute() * y.absolute())
    cos_phi = max(-1.0, min(1.0, cos_phi))  # защита от погрешности
    return math.degrees(math.acos(cos_phi))


if __name__ == "__main__":
    points = [Point(*map(float, input().split())) for _ in range(4)]
    print(f"{plane_angle(*points):.2f}")

# 12
