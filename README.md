# django-filters-mixin

[![PyPI version](https://badge.fury.io/py/django-filters-mixin.svg)](https://badge.fury.io/py/django-filters-mixin)
[![Python versions](https://img.shields.io/pypi/pyversions/django-filters-mixin.svg)](https://pypi.python.org/pypi/django-filters-mixin/)
[![Django versions](https://img.shields.io/pypi/djversions/django-filters-mixin.svg)](https://pypi.python.org/pypi/django-filters-mixin/)
[![Tests](https://github.com/bashu/django-filters-mixin/actions/workflows/test.yml/badge.svg)](https://github.com/bashu/django-filters-mixin/actions/workflows/test.yml)

Simple integration between [django-filter](https://github.com/carltongibson/django-filter) and [pagination](https://docs.djangoproject.com/en/stable/topics/pagination/).

## Requirements

You must have *django-filter* installed and configured, see the
[django-filter](https://github.com/carltongibson/django-filter) documentation for details and setup instructions.

## Installation

First install the module, preferably in a virtual environment. It can be installed from PyPI:

```shell
pip install django-filters-mixin
```

## Usage

The `FilterMixin` allows to use pagination together with filtering:
the page number is removed from the data passed to the filterset, so it is
never treated as a filter value. The parameter name is taken from the view's
`page_kwarg` attribute, `page` by default.

```python
# views.py

import django_filters
from django_filters.views import FilterView

from filters.views import FilterMixin


class CustomFilterSet(django_filters.FilterSet):
    # read https://django-filter.readthedocs.io/en/stable/guide/usage.html
    ...


class CustomFilterView(FilterMixin, FilterView):
    filterset_class = CustomFilterSet
    paginate_by = 12
    ...
```

## Contributing

If you've found a bug, implemented a feature or customized the template and
think it is useful then please consider contributing. Patches, pull requests or
just suggestions are welcome!

## License

`django-filters-mixin` is released under the BSD license.
