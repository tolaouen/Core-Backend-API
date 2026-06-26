from datetime import datetime
from sqlalchemy.dialects.postgresql import ARRAY
from fastapi import UploadFile
from typing import Optional

from app.utils.helpers import generate_reference, get_current_time
from app.models.Ecommerce.product_image import ProductImage
from app.schemas.Ecommerce.product_image import ProductImageBase


def test_get_current_time_returns_datetime():
    value = get_current_time()
    assert isinstance(value, datetime)


def test_generate_reference_format():
    ref = generate_reference("APT")
    assert ref.startswith("APT-")
    assert len(ref.split("-")[1]) == 8


def test_product_image_column_stores_text_array():
    assert isinstance(ProductImage.__table__.c.sub_image.type, ARRAY)


def test_product_image_schema_accepts_image_list():
    assert ProductImageBase.model_fields["sub_image"].annotation == list[str]


def test_product_column_stores_size_array():
    from app.models.Ecommerce.products import Product
    assert isinstance(Product.__table__.c.size.type, ARRAY)


def test_product_schema_accepts_size_list():
    from app.schemas.Ecommerce.products import ProductBase
    assert ProductBase.model_fields["size"].annotation == Optional[list[str]]


def test_normalize_upload_files_filters_empty_uploads():
    from unittest.mock import Mock

    from app.utils.helpers import normalize_upload_files

    valid = Mock(spec=UploadFile)
    valid.filename = "photo.jpg"
    empty = Mock(spec=UploadFile)
    empty.filename = ""

    assert normalize_upload_files([valid, empty]) == [valid]
    assert normalize_upload_files(valid) == [valid]
    assert normalize_upload_files(None) == []


def test_parse_form_array():
    from app.utils.helpers import parse_form_array

    # Test empty inputs
    assert parse_form_array(None) == []
    assert parse_form_array("") == []
    assert parse_form_array([]) == []

    # Test list inputs
    assert parse_form_array(["41", "42", "43"]) == ["41", "42", "43"]

    # Test JSON string array
    assert parse_form_array('["41", "42", "43"]') == ["41", "42", "43"]
    assert parse_form_array(['["41", "42", "43"]']) == ["41", "42", "43"]

    # Test comma-separated values
    assert parse_form_array("41,42,43") == ["41", "42", "43"]
    assert parse_form_array(["41,42", "43"]) == ["41", "42", "43"]
