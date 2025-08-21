class Scenario:
    BDD_TESTRAIL_TEMPLATE = 8
    TESTRAIL_CASE_TYPE_ID = 15
    TESTRAIL_CASE_PRIORITY_ID = 2
    TESTRAIL_CASE_ESTIMATE = '1m'
    TESTRAIL_CASE_CUSTOM_STEPS = 'null'

    def __init__(self, name, section_id, steps, background, examples=None):
        self._title = name
        self._template_id = self.BDD_TESTRAIL_TEMPLATE
        self._type_id = self.TESTRAIL_CASE_TYPE_ID
        self._priority_id = self.TESTRAIL_CASE_PRIORITY_ID
        self._estimate = self.TESTRAIL_CASE_ESTIMATE
        self._section_id = section_id
        self._custom_steps = self.TESTRAIL_CASE_CUSTOM_STEPS
        self._custom_preconds = background
        self._custom_scenariobdd = name
        self._custom_givenbdd = ''
        self._custom_steps_separated = []
        self._custom_examples = ''
        self._custom_automatizacion = 1
        self.parse_scenario_tests(steps)
        self.parse_scenario_examples(examples)

    def parse_scenario_tests(self, steps):
        preconds = []
        descriptions = []
        results = []
        current_section = None

        for step in steps:
            keyword = step['keyword'].strip()
            step_text = step.get('text', '').strip()

            if keyword == 'Given' and step['keywordType'] == 'Context':
                current_section = 'pre'
                preconds.append(f"Given {step_text}")
            elif keyword == 'When' and step['keywordType'] == 'Action':
                current_section = 'when'
                descriptions.append(f"When {step_text}")
            elif keyword == 'Then' and step['keywordType'] == 'Outcome':
                current_section = 'then'
                results.append(f"Then {step_text}")

            elif keyword in ('And', 'But') and step['keywordType'] == 'Conjunction':
                if current_section == 'pre':
                    preconds.append(f"{keyword} {step_text}")
                elif current_section == 'when':
                    descriptions[-1] += f"\n{keyword} {step_text}"
                elif current_section == 'then':
                    results[-1] += f"\n{keyword} {step_text}"

        custom_steps = self.format_bdd_tc_steps2(descriptions, results)
        precondition_str = "\n".join(preconds)
        self._custom_givenbdd = precondition_str
        self._custom_steps_separated = custom_steps

    def format_bdd_tc_steps2(self, whens: list[str], thens: list[str]) -> list[dict]:

        custom_steps = []
        for when_block, then_block in zip(whens, thens):

            content = ""
            expected = ""

            # Process the WHEN lines
            for line in when_block.split("\n"):
                line = line.strip()
                if self.detect_x_sentence2("When", line):
                    # Start a new content block
                    content = line
                else:
                    # Append to the current content
                    content += "\n" + line

            # Process the THEN lines
            for line in then_block.split("\n"):
                line = line.strip()
                if self.detect_x_sentence2("Then", line):
                    expected = line
                else:
                    expected += "\n" + line

            custom_steps.append({
                "content": content,
                "expected": expected,
                "additional_info": "",
                "refs": ""
            })

        return custom_steps

    @staticmethod
    def detect_x_sentence2(x, line):
        return line.startswith("x")

    def parse_scenario_examples(self, examples):
        if examples:
            for example in examples:
                headers = [cell['value'] for cell in example['tableHeader']['cells']]
                rows = [[cell['value'] for cell in row['cells']] for row in example['tableBody']]

                examples = " | " + " | ".join(headers) + " |"
                for sublista in rows:
                    examples += '\n | ' + ' | '.join(sublista) + ' |'
                self._custom_examples = examples

    @property
    def to_testrail_string(self):
        return {
            'title': f'{self._title}',
            'template_id': self._template_id,
            'type_id': self._type_id,
            'priority_id': self._priority_id,
            'estimate': self._estimate,
            'section_id': self._section_id,
            'custom_steps': self._custom_steps_separated,
            'custom_preconds': self._custom_preconds,
            'custom_scenariobdd': self._title,
            'custom_givenbdd': self._custom_givenbdd,
            'custom_steps_separated': self._custom_steps_separated,
            'custom_examples': self._custom_examples,
            'custom_automation': self._custom_automatizacion
        }
