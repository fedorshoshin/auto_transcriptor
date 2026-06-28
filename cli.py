import typer
import transcriptor
import file_writer
import stenographer
app = typer.Typer()


@app.command()
def path(path: str):
    print(path)


@app.command()
def transcribe(filepath: str):
    file_writer.create_file(transcriptor.speech_to_text(filepath))

