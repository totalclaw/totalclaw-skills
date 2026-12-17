"""officekit: build, inspect and convert Office documents (Word / Excel / PowerPoint).

Documents are described as small JSON "projects" (doc / sheet / deck). They are
rendered to .docx / .xlsx / .pptx with pure-Python writers, so building works the
same on Windows, macOS and Linux. The desktop office suite installed on the
machine (Microsoft Office or WPS on Windows; Microsoft Office, Keynote / Pages /
Numbers on macOS; LibreOffice anywhere) is only used for conversion, PDF export
and opening files for the user.

The package never touches the network, never installs anything, and never
closes or kills office windows it did not open itself.
"""

__version__ = "1.0.0"
