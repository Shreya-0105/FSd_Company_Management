from rest_framework import serializers
from .models import Company

class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = '__all__'  # include id, company_name, email_id, etc.

    def validate_company_name(self, value):
        value = value.strip()
        if len(value) < 5:
            raise serializers.ValidationError("Company name must be at least 5 characters.")
        return value
