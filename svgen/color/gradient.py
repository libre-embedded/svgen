"""
A module implementing interfaces for gradients.
"""

# third-party
from svgen.element import Element


def lightness_gradient(
    *stops: tuple[str, str], tag: str = "radialGradient", **kwargs
) -> Element:
    """Create a radial gradient definition."""

    gradient = Element(tag=tag, **kwargs)

    for offset, color in stops:
        gradient.children.append(
            Element(tag="stop", offset=offset, attrib={"stop-color": color})
        )

    return gradient
