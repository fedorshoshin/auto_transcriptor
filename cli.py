import typer
import stenographer
import file_writer

app = typer.Typer()


@app.command()
def path(path: str):
    print(path)


@app.command()
def transcribe(filepath: str):
    file_writer.save_to_file(stenographer.speech_to_text(filepath))


if __name__ == "__main__":
    app()
