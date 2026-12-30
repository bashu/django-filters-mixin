from django.contrib.auth.models import User
from django.http import QueryDict
from django.test import RequestFactory

import django_filters
import pytest
from django_filters.views import FilterView

from filters.views import FilterMixin


class UserFilterSet(django_filters.FilterSet):
    class Meta:
        model = User
        fields = ["is_staff"]

    def __init__(self, data: QueryDict | None = None, **kwargs: object) -> None:
        super().__init__(data or QueryDict("is_staff=true"), **kwargs)


class UserListView(FilterMixin, FilterView):
    filterset_class = UserFilterSet
    paginate_by = 2
    queryset = User.objects.order_by("username")


@pytest.mark.django_db
@pytest.mark.parametrize("page_kwarg", ["page", "p"])
def test_default_filters_kept_on_next_page(page_kwarg: str) -> None:
    for name in ("alice", "bob", "carol"):
        User.objects.create(username=name, is_staff=True)

    User.objects.create(username="adam", is_staff=False)

    request = RequestFactory().get("/", {page_kwarg: "2"})
    response = UserListView.as_view(page_kwarg=page_kwarg)(request)

    assert [user.username for user in response.context_data["object_list"]] == ["carol"]
