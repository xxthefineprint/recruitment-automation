# Recruitment Automation

**People. Business. Technology.**

A portfolio project by Jenniffer Balasa exploring practical automation for recruitment operations. Inspired by experience organizing incoming job applications, this demonstration separates administrative role routing from hiring decisions.

## Objective

Reduce repetitive application organization and create a structured queue for recruiter verification.

## Workflow

Application subject → role suggestion → manual routing for ambiguous requests → recruiter review → confirmed tracker entry.

## Try the offline demonstration

Requires Python 3. No external dependencies, credentials or AI API are needed.

```sh
python demo.py
python -m unittest -v
```

The script reads five fictional application records and generates `review_queue.csv`. Every record remains pending human review. Unknown or multiple role matches are routed manually.

## Project files

- [demo.py](demo.py): deterministic role-routing prototype
- [sample_applications.csv](sample_applications.csv): synthetic application subjects
- [test_demo.py](test_demo.py): unit tests for routing behavior
- [AI workflow design](docs/ai-workflow.md): proposed AI-assisted implementation, safeguards and evaluation plan

## Scope and limitations

This is an offline, rule-based proof of concept, not a deployed AI application or applicant screening system. The AI-assisted design is documented separately. It does not evaluate candidate suitability, rank applicants, reject applications or connect to a real inbox. No confidential employer or candidate information is included. Production performance has not been measured.

## Professional competencies

Global and niche talent acquisition · People operations · Process improvement · Digital workflow automation · Human oversight

## Author

Jenniffer Balasa — Computer Science graduate and HR operations professional.

[Professional portfolio](https://app.notion.com/p/jennifferbalasa/) | [LinkedIn](https://linkedin.com/in/jenniffer-balasa)


[Related portfolio case study — Digital HR & Workflow Optimization](https://app.notion.com/p/42714dd46b678109958ded107df7378f)
