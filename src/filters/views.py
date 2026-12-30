from __future__ import annotations

from typing import TYPE_CHECKING

from django_filters import views as filters_views

if TYPE_CHECKING:
    from typing import Any

    from django_filters import FilterSet

__all__ = ["FilterMixin"]


class FilterMixin(filters_views.FilterMixin):
    """Drop the page number query parameter before it reaches the filterset.

    This lets pagination and filtering be combined in one view without the
    page number being treated as filter data. The parameter name is taken from
    the view's ``page_kwarg`` attribute, ``page`` by default.
    """

    def get_filterset_kwargs(self, filterset_class: type[FilterSet]) -> dict[str, Any]:
        kwargs = super().get_filterset_kwargs(filterset_class)

        page_kwarg = getattr(self, "page_kwarg", "page")

        if kwargs["data"] is not None and page_kwarg in kwargs["data"]:
            data = kwargs["data"].copy()
            del data[page_kwarg]
            kwargs["data"] = data

        return kwargs
