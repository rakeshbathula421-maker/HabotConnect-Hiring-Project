class StudentOnboardingSerializer(serializers.Serializer):
    ...

    def validate_phone(self, value):
        if not value.isdigit():
            raise serializers.ValidationError(
                "Phone number must contain only digits."
            )

        if len(value) != 10:
            raise serializers.ValidationError(
                "Phone number must be exactly 10 digits."
            )

        return value

    def validate_consent(self, value):
        if value is False:
            raise serializers.ValidationError(
                "Parental consent is required."
            )
        return value

    def validate(self, data):
        if (
            data["learning_difficulty"] == "Other"
            and data["city"] == ""
        ):
            raise serializers.ValidationError(
                "City cannot be empty."
            )

        return data