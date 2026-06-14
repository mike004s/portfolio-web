from django.http import FileResponse, Http404
from pathlib import Path
from django.conf import settings


def index(request):
    """Serve the raw portfolio.htm file from project root as the site index.

    Uses FileResponse to return the file contents so relative links resolve
    correctly in the browser.
    """
    file_path = Path(settings.BASE_DIR) / 'portfolio.htm'
    try:
        return FileResponse(open(file_path, 'rb'), content_type='text/html')
    except FileNotFoundError:
        raise Http404('portfolio.htm not found')
