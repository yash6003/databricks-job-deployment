bundle:
  name: databricks-job-deployment

resources:
  jobs:
    demo_employee_job:
      name: demo_employee_job_github

      tasks:
        - task_key: employee_processing
          notebook_task:
            notebook_path: ./jobs/job_demo_notebook.py

targets:
  dev:
    mode: development
    default: true
