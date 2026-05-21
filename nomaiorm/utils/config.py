from configparser import ConfigParser
from pathlib import Path


def config(file: Path, section: str):
    parser = ConfigParser()
    # read config file

    if not file.exists():
        raise FileNotFoundError("config file does not exist")
    parser.read(file)

    # get section, default to postgresql
    value = {}
    if parser.has_section(section):
        params = parser.items(section)
        for param in params:
            value[param[0]] = param[1]
    else:
        raise AttributeError(
            f'Section {section} not found in the {file} file')

    return value


if __name__ == "__main__":
    p_config = config(
        file=Path.cwd() / "test" / "configs" / "database.ini",
        section="db")

    print(p_config)
