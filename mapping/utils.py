def arcsec_to_x_dms(x_seconds: int) -> tuple[int, int, int]:
    n = int(x_seconds) % 1296000
    d, r = divmod(n, 3600)
    m, s = divmod(r, 60)
    return d, m, s

def arcsec_to_y_dms(y_seconds: int) -> tuple[int, int, int]:
    n = int(y_seconds) % 648000
    d, r = divmod(n, 3600)
    m, s = divmod(r, 60)
    return d, m, s

def map_xy_to_dms(dimensions: tuple[int, int], xy: tuple[int, int]) -> str:
    w, h = dimensions
    x, y = xy

    if w != h * 2:
        raise ValueError("Dimensions are not 2:1 aspect ratio")

    x_scale = 1296000/w
    y_scale = 648000/h
    
    x_direction = "W" if x < w / 2 else "E"
    y_direction = "N" if y < h / 2 else "S"

    x_seconds = int(round(abs(x - w / 2) * x_scale))
    y_seconds = int(round(abs(h / 2 - y) * y_scale))

    x_d, x_m, x_s = arcsec_to_x_dms(x_seconds)
    y_d, y_m, y_s = arcsec_to_y_dms(y_seconds)

    x_str = f"X: {x_d}° {x_m}′ {x_s}″ {x_direction}"
    y_str = f"Y: {y_d}° {y_m}′ {y_s}″ {y_direction}"

    return f"{y_str}, {x_str}"
    
    

if __name__ == "__main__":
    dims = (200, 100)
    xy = (100,50)

    print(map_xy_to_dms(dims, xy))