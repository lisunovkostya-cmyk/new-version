class Schema:

    identifier: Identifier

    name: str

    version: str

    metadata: Metadata

    entity_types: dict[str, EntityType]

    relation_types: dict[str, RelationType]

    property_types: dict[str, PropertyType]

    event_types: dict[str, EventType]

@dataclass(slots=True)
class SchemaElement:
    identifier: Identifier
    name: str
    description: str | None = None
    metadata: Metadata = field(default_factory=Metadata)