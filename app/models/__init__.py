import pkgutil
import importlib
import pathlib

package_dir = pathlib.Path(__file__).resolve().parent

# Keep track of all classes we want to export
__all__ = []

for module_info in pkgutil.iter_modules([str(package_dir)]):
    if not module_info.ispkg:
        module = importlib.import_module(f"{__name__}.{module_info.name}")
        # Loop through all attributes in the module
        for attr_name in dir(module):
            attr = getattr(module, attr_name)
            # Check if it's a subclass of db.Model (ignore db itself)
            try:
                from app.extensions import db
                if isinstance(attr, type) and issubclass(attr, db.Model):
                    globals()[attr_name] = attr  # Add to current namespace
                    __all__.append(attr_name)
            except Exception:
                pass
