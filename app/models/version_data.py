from dataclasses import dataclass

from models.date import Date

@dataclass
class VersionData:
    fecha_lanzamiento: Date
    fecha_directo: Date