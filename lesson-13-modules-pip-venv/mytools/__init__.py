"""mytools - a small PACKAGE (a folder of modules).

The __init__.py file turns the folder into a package. Whatever is imported here
becomes available directly as `mytools.<name>`.
"""

from mytools.costs import monthly_cost, yearly_cost
from mytools.text import clean_name, mask_secret

__all__ = ["monthly_cost", "yearly_cost", "clean_name", "mask_secret"]
