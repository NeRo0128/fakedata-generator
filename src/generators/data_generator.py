"""
Data generators using Faker library
"""
from faker import Faker
from typing import List, Dict, Any
import random
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)


class DataGenerator:
    """Generates fake data using Faker"""
    
    # Available data types and their Faker methods
    DATA_TYPES = {
        "name": {"es": "name", "en": "name"},
        "first_name": {"es": "first_name", "en": "first_name"},
        "last_name": {"es": "last_name", "en": "last_name"},
        "email": {"es": "email", "en": "email"},
        "phone": {"es": "phone_number", "en": "phone_number"},
        "address": {"es": "address", "en": "address"},
        "city": {"es": "city", "en": "city"},
        "country": {"es": "country", "en": "country"},
        "company": {"es": "company", "en": "company"},
        "job": {"es": "job", "en": "job"},
        "text": {"es": "text", "en": "text"},
        "sentence": {"es": "sentence", "en": "sentence"},
        "paragraph": {"es": "paragraph", "en": "paragraph"},
        "url": {"es": "url", "en": "url"},
        "username": {"es": "user_name", "en": "user_name"},
        "password": {"es": "password", "en": "password"},
        "date": {"es": "date", "en": "date"},
        "datetime": {"es": "date_time", "en": "date_time"},
        "boolean": {"es": "boolean", "en": "boolean"},
        "integer": {"es": "random_int", "en": "random_int"},
        "float": {"es": "random_float", "en": "random_float"},
        "uuid": {"es": "uuid4", "en": "uuid4"},
        "ipv4": {"es": "ipv4", "en": "ipv4"},
        "ssn": {"es": "ssn", "en": "ssn"},
        "credit_card": {"es": "credit_card_number", "en": "credit_card_number"},
        "iban": {"es": "iban", "en": "iban"},
        "currency_code": {"es": "currency_code", "en": "currency_code"},
        "file_name": {"es": "file_name", "en": "file_name"},
        "mime_type": {"es": "mime_type", "en": "mime_type"},
        "user_agent": {"es": "user_agent", "en": "user_agent"},
        "postal_code": {"es": "postcode", "en": "postcode"},
        "latitude": {"es": "latitude", "en": "latitude"},
        "longitude": {"es": "longitude", "en": "longitude"},
        "color": {"es": "color_name", "en": "color_name"},
        "hex_color": {"es": "hex_color", "en": "hex_color"},
    }
    
    def __init__(self, locale: str = "es_ES"):
        """
        Initialize data generator
        
        Args:
            locale: Locale for generated data (es_ES or en_US)
        """
        self.locale = locale
        self.faker = Faker(locale)
        logger.info(f"DataGenerator initialized with locale: {locale}")
    
    @classmethod
    def get_available_types(cls) -> List[str]:
        """Get list of available data types"""
        return sorted(cls.DATA_TYPES.keys())
    
    def generate_value(self, data_type: str, **kwargs) -> Any:
        """
        Generate a single fake value of specified type
        
        Args:
            data_type: Type of data to generate
            **kwargs: Additional parameters for specific generators
        
        Returns:
            Generated fake value
        """
        try:
            # Determine language code from locale
            lang = "es" if self.locale.startswith("es") else "en"
            
            if data_type not in self.DATA_TYPES:
                logger.warning(f"Unknown data type: {data_type}, using text")
                return self.faker.text(max_nb_chars=50)
            
            faker_method = self.DATA_TYPES[data_type][lang]
            
            # Special handling for certain types
            if data_type == "integer":
                min_val = kwargs.get("min", 1)
                max_val = kwargs.get("max", 100000)
                return self.faker.random_int(min=min_val, max=max_val)
            
            elif data_type == "float":
                min_val = kwargs.get("min", 0.0)
                max_val = kwargs.get("max", 1000.0)
                return round(self.faker.random.uniform(min_val, max_val), 2)
            
            elif data_type == "boolean":
                return self.faker.boolean()
            
            elif data_type == "date":
                return self.faker.date_between(
                    start_date=kwargs.get("start_date", "-30y"),
                    end_date=kwargs.get("end_date", "today")
                )
            
            elif data_type == "datetime":
                return self.faker.date_time_between(
                    start_date=kwargs.get("start_date", "-1y"),
                    end_date=kwargs.get("end_date", "now")
                )
            
            # Default: call Faker method directly
            method = getattr(self.faker, faker_method)
            return method()
        
        except Exception as e:
            logger.error(f"Error generating {data_type}: {str(e)}")
            return None
    
    def generate_record(self, fields: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate a single record with multiple fields
        
        Args:
            fields: List of field definitions with 'name' and 'type'
        
        Returns:
            Dictionary with generated data
        """
        record = {}
        for field in fields:
            field_name = field.get("name")
            field_type = field.get("type", "text")
            field_params = field.get("params", {})
            
            if field_name:
                record[field_name] = self.generate_value(field_type, **field_params)
        
        return record
    
    def generate_batch(self, fields: List[Dict[str, Any]], count: int = 100) -> List[Dict[str, Any]]:
        """
        Generate multiple records
        
        Args:
            fields: List of field definitions
            count: Number of records to generate
        
        Returns:
            List of generated records
        """
        logger.info(f"Generating {count} records with {len(fields)} fields")
        
        records = []
        for i in range(count):
            record = self.generate_record(fields)
            records.append(record)
            
            # Log progress every 100 records
            if (i + 1) % 100 == 0:
                logger.debug(f"Generated {i + 1}/{count} records")
        
        logger.info(f"Successfully generated {len(records)} records")
        return records
    
    def generate_coherent_person(self) -> Dict[str, Any]:
        """
        Generate a coherent person record with related data
        
        Returns:
            Dictionary with person data
        """
        # Generate birth date first
        birth_date = self.faker.date_of_birth(minimum_age=18, maximum_age=80)
        age = (datetime.now().date() - birth_date).days // 365
        
        # Generate gender-appropriate name
        gender = random.choice(["male", "female"])
        
        if gender == "male":
            first_name = self.faker.first_name_male()
        else:
            first_name = self.faker.first_name_female()
        
        last_name = self.faker.last_name()
        full_name = f"{first_name} {last_name}"
        
        # Generate coherent email based on name
        email_name = f"{first_name.lower()}.{last_name.lower()}"
        email = f"{email_name}@{self.faker.free_email_domain()}"
        
        return {
            "first_name": first_name,
            "last_name": last_name,
            "full_name": full_name,
            "email": email,
            "birth_date": birth_date,
            "age": age,
            "gender": gender,
            "phone": self.faker.phone_number(),
            "address": self.faker.address(),
            "city": self.faker.city(),
            "country": self.faker.country(),
        }
