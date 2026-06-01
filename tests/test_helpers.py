from datetime import datetime
from sqlalchemy import Text

from app.utils.helpers import generate_reference, get_current_time
from app.models.contruction_tools.product_image import ProductImage
from app.schemas.contruction_tools.product_image import ProductImageBase


def test_get_current_time_returns_datetime():
    value = get_current_time()
    assert isinstance(value, datetime)


def test_generate_reference_format():
    ref = generate_reference("APT")
    assert ref.startswith("APT-")
    assert len(ref.split("-")[1]) == 8


def test_product_image_column_supports_long_image_urls():
    assert isinstance(ProductImage.__table__.c.image_url.type, Text)


def test_product_image_schema_has_no_length_limit():
    assert ProductImageBase.model_fields["image_url"].metadata == []
