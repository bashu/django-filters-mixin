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

### Why is it needed?

Suppose a filterset applies default values when no filters are selected:

```python
from django.http import QueryDict


class UserFilterSet(django_filters.FilterSet):
    class Meta:
        model = User
        fields = ["is_staff"]

    def __init__(self, data=None, **kwargs):
        super().__init__(data or QueryDict("is_staff=true"), **kwargs)
```

The first page, `/`, shows only staff users. Without the mixin, `/?page=2`
shows the second page of *all* users: the page number makes `data` non-empty,
so the default values are not applied. With the mixin, both pages show staff
users only.

## Testing

The test suite uses [pytest](https://pytest.org/) and
[pytest-django](https://pytest-django.readthedocs.io/), and runs entirely
against an in-memory SQLite database - no external database setup is
required:

```console
$ uv run --group dev pytest
```

For testing against the full matrix of supported Python and Django versions,
install tox (`pip install tox`) and run `tox` from the source checkout:

```console
$ tox
```

## Contributing

If you've found a bug, implemented a feature or customized the template and
think it is useful then please consider contributing. Patches, pull requests or
just suggestions are welcome!

## License

`django-filters-mixin` is released under the BSD license.
