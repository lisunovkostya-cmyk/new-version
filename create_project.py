from pathlib import Path

PROJECT = "knowledge_builder"

TREE = [
    # app
    "app/builder.py",
    "app/cli.py",
    "app/api.py",

    # domain/models
    "domain/models/identifier.py",
    "domain/models/metadata.py",
    "domain/models/property.py",
    "domain/models/concept.py",
    "domain/models/relation.py",
    "domain/models/example.py",
    "domain/models/exercise.py",
    "domain/models/lesson.py",
    "domain/models/module.py",
    "domain/models/course.py",
    "domain/models/tag.py",
    "domain/models/attribute.py",

    # domain/graph
    "domain/graph/graph.py",
    "domain/graph/graph_node.py",
    "domain/graph/graph_edge.py",
    "domain/graph/graph_index.py",
    "domain/graph/graph_statistics.py",

    # domain/ontology
    "domain/ontology/ontology.py",
    "domain/ontology/namespace.py",
    "domain/ontology/vocabulary.py",
    "domain/ontology/taxonomy.py",
    "domain/ontology/schema.py",

    # domain/relations
    "domain/relations/relation_type.py",
    "domain/relations/relation_rules.py",
    "domain/relations/relation_validator.py",

    # domain/enums
    "domain/enums/language.py",
    "domain/enums/difficulty.py",
    "domain/enums/concept_type.py",
    "domain/enums/property_type.py",
    "domain/enums/relation_type.py",
    "domain/enums/node_type.py",

    # domain/interfaces
    "domain/interfaces/graph_repository.py",
    "domain/interfaces/serializer.py",
    "domain/interfaces/repository.py",

    # domain/validation
    "domain/validation/validator.py",
    "domain/validation/validation_result.py",
    "domain/validation/validation_issue.py",

    # application/pipeline
    "application/pipeline/pipeline.py",
    "application/pipeline/pipeline_stage.py",
    "application/pipeline/build_context.py",

    # application/compiler
    "application/compiler/compiler.py",
    "application/compiler/compiled_graph.py",
    "application/compiler/statistics_builder.py",

    # application/semantic
    "application/semantic/semantic.py",
    "application/semantic/semantic_result.py",
    "application/semantic/semantic_issue.py",
    "application/semantic/semantic_rules.py",

    # application/reasoner
    "application/reasoner/reasoner.py",
    "application/reasoner/reasoner_result.py",
    "application/reasoner/inference.py",
    "application/reasoner/rule_engine.py",
    "application/reasoner/rules/transitive_rule.py",
    "application/reasoner/rules/inverse_rule.py",
    "application/reasoner/rules/hierarchy_rule.py",
    "application/reasoner/rules/dependency_rule.py",
    "application/reasoner/rules/synonym_rule.py",

    # application/generator
    "application/generator/generator.py",
    "application/generator/pdf_generator.py",
    "application/generator/lesson_generator.py",
    "application/generator/exercise_generator.py",

    # infrastructure/loader
    "infrastructure/loader/loader.py",
    "infrastructure/loader/yaml_loader.py",
    "infrastructure/loader/json_loader.py",
    "infrastructure/loader/markdown_loader.py",

    # infrastructure/storage
    "infrastructure/storage/repository.py",
    "infrastructure/storage/mongo_reader.py",
    "infrastructure/storage/mongo_writer.py",

    # infrastructure/exporters
    "infrastructure/exporters/json_exporter.py",
    "infrastructure/exporters/yaml_exporter.py",
    "infrastructure/exporters/pdf_exporter.py",

    # infrastructure/logging
    "infrastructure/logging/logger.py",
    "infrastructure/logging/formatter.py",

    # infrastructure/config
    "infrastructure/config/settings.py",
    "infrastructure/config/constants.py",

    # shared/exceptions
    "shared/exceptions/builder_exception.py",
    "shared/exceptions/compiler_exception.py",
    "shared/exceptions/validation_exception.py",

    # shared/serialization
    "shared/serialization/serializer.py",
    "shared/serialization/json_serializer.py",
    "shared/serialization/yaml_serializer.py",

    # shared/diagnostics
    "shared/diagnostics/diagnostics.py",
    "shared/diagnostics/report.py",

    # shared/utils
    "shared/utils/helpers.py",
    "shared/utils/collections.py",
    "shared/utils/text.py",
]


def create_init(directory: Path):
    """Создает __init__.py во всех пакетах."""
    init = directory / "__init__.py"
    init.touch(exist_ok=True)


def create_file(path: Path):
    """Создает файл с минимальным содержимым."""
    path.parent.mkdir(parents=True, exist_ok=True)

    if not path.exists():
        path.write_text(
            f'"""{path.stem}"""\n',
            encoding="utf-8"
        )


def main():
    root = Path(PROJECT)
    root.mkdir(exist_ok=True)

    created_dirs = set()

    for item in TREE:
        file_path = root / item

        create_file(file_path)

        current = file_path.parent
        while current != root.parent:
            if current not in created_dirs:
                create_init(current)
                created_dirs.add(current)

            if current == root:
                break

            current = current.parent

    print("=" * 60)
    print("Knowledge Builder V2 structure created successfully.")
    print("=" * 60)


if __name__ == "__main__":
    main()