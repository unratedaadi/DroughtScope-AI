import argparse, json
import numpy as np
from .raster import read_raster, write_raster
from .indices import vegetation_indices
from .metrics import segmentation_metrics

def main():
    p = argparse.ArgumentParser(prog="droughtscope")
    sub = p.add_subparsers(dest="command", required=True)
    i = sub.add_parser("indices", help="Calculate NDVI, NDMI, EVI from a band stack")
    i.add_argument("--input", required=True); i.add_argument("--output", required=True)
    i.add_argument("--bands", nargs="+", default=["B2","B3","B4","B8","B11","B12"])
    e = sub.add_parser("evaluate", help="Evaluate a prediction raster against a reference mask")
    e.add_argument("--reference", required=True); e.add_argument("--prediction", required=True)
    a = p.parse_args()
    if a.command == "indices":
        data, profile = read_raster(a.input); out = vegetation_indices(data, tuple(a.bands))
        profile.update(count=3, descriptions=("NDVI","NDMI","EVI"))
        write_raster(a.output, out, profile); print(f"Wrote {a.output}")
    elif a.command == "evaluate":
        ref, _ = read_raster(a.reference); pred, _ = read_raster(a.prediction)
        result = segmentation_metrics(ref.squeeze(), pred.squeeze())
        print(json.dumps(result, indent=2))

if __name__ == "__main__": main()

