from rest_framework.routers import SimpleRouter

from sales.apps import SalesConfig
from sales.views import ContactViewSet, NetworkNodeViewSet, ProductViewSet

app_name = SalesConfig.name

router = SimpleRouter()
router.register("network_nodes", NetworkNodeViewSet, basename="networknode")
router.register("products", ProductViewSet, basename="product")
router.register("contacts", ContactViewSet, basename="contact")

urlpatterns = router.urls
