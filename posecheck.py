"""Dependency-free diagnostics for uniformly sampled 3D positions."""
import math


def analyze(samples, fps, ground=0.0, contact_tolerance=0.02):
    """Report speed, acceleration and horizontal drift during ground contact.

    Samples are XYZ positions in a Z-up coordinate system. Contact is inferred
    from both endpoints being within tolerance of the ground.
    """
    if not math.isfinite(fps) or fps <= 0:
        raise ValueError("fps must be finite and positive")
    if not math.isfinite(ground) or not math.isfinite(contact_tolerance) or contact_tolerance < 0:
        raise ValueError("invalid ground or tolerance")
    points = [tuple(float(v) for v in p) for p in samples]
    if len(points) < 2 or any(len(p) != 3 or not all(map(math.isfinite, p)) for p in points):
        raise ValueError("at least two finite XYZ samples are required")
    velocity = [tuple((b[i] - a[i]) * fps for i in range(3))
                for a, b in zip(points, points[1:])]
    speed = [math.hypot(*v) for v in velocity]
    acceleration = [math.dist(a, b) * fps for a, b in zip(velocity, velocity[1:])]
    drift = sum(math.hypot(b[0]-a[0], b[1]-a[1])
                for a, b in zip(points, points[1:])
                if abs(a[2]-ground) <= contact_tolerance
                and abs(b[2]-ground) <= contact_tolerance)
    return {"samples": len(points), "duration_seconds": (len(points)-1)/fps,
            "peak_speed": max(speed), "peak_acceleration": max(acceleration, default=0.0),
            "minimum_height": min(p[2]-ground for p in points),
            "contact_horizontal_distance": drift}

if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description="Analyze a JSON array of XYZ positions")
    parser.add_argument("file")
    parser.add_argument("--fps", type=float, required=True)
    parser.add_argument("--ground", type=float, default=0)
    parser.add_argument("--tolerance", type=float, default=0.02)
    args = parser.parse_args()
    with open(args.file, encoding="utf8") as f:
        print(json.dumps(analyze(json.load(f), args.fps, args.ground, args.tolerance), indent=2))
