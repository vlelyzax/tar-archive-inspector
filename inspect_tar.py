import tarfile
def list_contents(path: str) -> list[str]:
    with tarfile.open(path, 'r:*') as tar: return tar.getnames()
