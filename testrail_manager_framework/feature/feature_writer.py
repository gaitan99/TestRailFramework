class FeatureWriter:

    def __init__(self, input_text, file_path):
        self.write_gherkin_file(input_text, file_path)

    def write_gherkin_file(self, feature_dict, filepath):
        lines = []

        feature = feature_dict.get('feature', {})
        self._add_feature_tags(lines, feature.get('tags'))
        self._add_feature_title_and_description(lines, feature)

        for child in feature.get('children', []):
            if 'background' in child:
                self._add_background(lines, child['background'])
            elif 'scenario' in child:
                self._add_scenario(lines, child['scenario'])

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("\n".join(lines))

    def _add_feature_tags(self, lines, tags):
        if tags:
            lines.append(' '.join(tag['name'] for tag in tags))

    def _add_feature_title_and_description(self, lines, feature):
        lines.append(f"Feature: {feature.get('name', '').strip()}")
        description = feature.get('description')
        if description:
            for line in description.splitlines():
                lines.append(f"  {line}")
        lines.append("")

    def _add_background(self, lines, background):
        lines.append("  Background:")
        for step in background.get('steps', []):
            lines.append(f"    {step['keyword'].strip()} {step['text'].strip()}")
        lines.append("")

    def _add_scenario(self, lines, scenario):
        tags = scenario.get('tags')
        if tags:
            lines.append('  ' + ' '.join(tag['name'] for tag in tags))

        scenario_name = scenario.get('name', '').strip()
        examples = scenario.get('examples')

        if examples:
            lines.append(f"  Scenario Outline: {scenario_name}")
        else:
            lines.append(f"  Scenario: {scenario_name}")

        for step in scenario.get('steps', []):
            lines.append(f"    {step['keyword'].strip()} {step['text'].strip()}")
        lines.append("")

        if examples:
            for example in examples:
                self._add_examples(lines, example)

    def _add_examples(self, lines, example):
        tags = example.get('tags')
        if tags:
            lines.append('    ' + ' '.join(tag['name'] for tag in tags))

        lines.append(f"    Examples: {example.get('name', '').strip()}")

        header_cells = [cell['value'] for cell in example.get('tableHeader', {}).get('cells', [])]
        lines.append(f"      | {' | '.join(header_cells)} |")

        for row in example.get('tableBody', []):
            row_cells = [cell['value'] for cell in row.get('cells', [])]
            lines.append(f"      | {' | '.join(row_cells)} |")
        lines.append("")
