from functools import lru_cache

from fastapi import APIRouter, File, UploadFile


router = APIRouter(tags=["scene graph"])


@lru_cache(maxsize=1)
def get_controller():
    from .RelTRController import RelTRController

    return RelTRController()


@router.post("/sgg-gen")
def generate_scene_graph(file: UploadFile = File(...)):
    return get_controller().sgg_controller(file)


@router.get("/res-sgg/{filename}")
def get_scene_graph_result(filename: str):
    return get_controller().upload_image(filename)
