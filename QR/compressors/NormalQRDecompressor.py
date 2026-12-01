class NormalQRDecompressor:

    OBJECTIVE_FIELDS = "objective_fields"
    SUBJECTIVE_FIELDS = "subjective_fields"

    """
    Decompresses a QR string of form <generic_fields> <section_separator> <objective/subjectivefields>.
    Returns dictionary with key as field name and value as decompressed data.
    """

    def __init__(self, schema):
        self.schema = schema

    def decompress(self,
                    qr_string : str
    ):
        schema = self.schema
        field_separator = schema["field_separator"]
        header, separator, payload = qr_string.partition(
            schema["section_separator"]
        )

        if not separator:
            raise ValueError("Missing QR data section.")

        generic_fields, separator, kind = header.rpartition(field_separator) # rpartition splits at last occurrence
        if not separator:
            raise ValueError("Field separator not found in QR string?")

        output = self._decode_fields(
            generic_fields, schema["generic_fields"], field_separator
        )
        if output["schemaVersion"] != schema["schema"]:
            raise ValueError(f"Unsupported QR schema version {output['schemaVersion']}")

        output.update(
            self._decode_fields(payload, schema[self.OBJECTIVE_FIELDS if kind == "O" else self.SUBJECTIVE_FIELDS], field_separator)
        )
        return output


    """
    Decompresses individual sections.
    Takes the section's schema (in dictionary form) as parameter.
    Returns dictionary with key as field name and value as decompressed data.
    """
    @staticmethod
    def _decode_fields(section : str, fields : dict, separator: str):
        fields_by_marker = {field["marker"]: field for field in fields}
        output = {}

        for token in section.split(separator):
            marker, value = token[:1], token[1:]
            if marker not in fields_by_marker:
                # !r makes it print as repr, so "test" instead of just test
                # helps spot empty strings
                raise ValueError(f"Unknown field marker {marker!r}")

            field = fields_by_marker[marker]
            name = field["name"]
            if name in output:
                raise ValueError(f"Duplicate field {name!r}")

            match field["type"]:
                case "integer":
                    if not value.isdigit():
                        raise ValueError(f"Value {value!r} should be integer")
                    output[name] = int(value)
                case "float":
                    try:
                        float(value)
                    except ValueError:
                        raise ValueError(f"Value {value!r} should be float")
                    output[name] = float(value)
                case "boolean":
                    if value not in ("0", "1"):
                        raise ValueError(f"{name!r} must be encoded as 0 or 1")
                    output[name] = value == "1"
                case "string":
                    output[name] = value
                case _:
                    raise ValueError(f"Unsupported field type {field['type']!r}")

        missing = [field["name"] for field in fields if field["name"] not in output]
        if missing:
            raise ValueError(f"Missing fields: {', '.join(missing)}")

        return output