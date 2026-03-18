# PoC (Proof of Concept) Scripts

This directory is used to store your vulnerability exploit scripts (PoCs).

## How to Use

1.  **Place Your Scripts Here**: Put your Python PoC scripts in this directory. You can follow the structure of `example_poc.py`.
2.  **Register the PoC**: Use the main CLI to register your script so the framework knows about it.
    ```sh
    python crto_ai_assistant.py exploit register <your_poc_name> pocs/your_script.py
    ```
3.  **List Available PoCs**:
    ```sh
    python crto_ai_assistant.py exploit list
    ```
4.  **Run the PoC**: Execute your script against a target.
    ```sh
    python crto_ai_assistant.py exploit run <your_poc_name> --target 10.10.10.1 --port 8080 --lhost 192.168.1.100
    ```

## Script Guidelines

For best compatibility with the framework, your PoC scripts should:

*   Use Python's `argparse` to handle command-line arguments.
*   Clearly define necessary arguments like `--target`, `--port`, `--lhost`, `--lport`, etc.
*   Provide clear output indicating success or failure.

