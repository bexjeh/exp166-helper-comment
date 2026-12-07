"""Helper module for the GPS joke entry."""

# The joke lives in this one module so the entrypoint only has to ask for it.

JOKE = "Recalculating... and honestly, at this point I am just guessing too."


def gps_line():
    """Return the single joke line the GPS says to the lost driver."""
    return JOKE
