def minimum_colour_change(colours):
    """
    Calculate the minimum number of colour changes needed to paint using two brushes,
    assuming each brush can only paint one colour at a time and each colour is used
    at most once per brush.

    Parameters:
        colours (list): A list of integers representing the colours to paint.

    Returns:
        int: The minimum number of colour changes required using two brushes.
    """
    brush1 = 0
    brush2 = 0

    change = 0

    colours = set(colours)
    colours = list(colours)

    brush1 = len(colours)/2 - 1
    brush2 = len(colours)/2 - 1
    change = int(brush1 + brush2)

    return change

colours = [5, 5, 2, 6, 2]
print(minimum_colour_change(colours))