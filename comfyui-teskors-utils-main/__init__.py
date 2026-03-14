from .nodes.save_load_pose import TSSavePoseDataAsPickle, TSLoadPoseDataPickle
from .nodes.openpose_smoother import KPSSmoothPoseDataAndRender
from .nodes.load_video_batch import LoadVideoBatchListFromDir
from .nodes.rename_files import RenameFilesInDir
from .nodes.color_match import TSColorMatchSequentialBias
from .nodes.preview_image_metadata import PreviewImageNoMetadata
from .nodes.video_combine_metadata import TSVideoCombineNoMetadata
from .nodes.upscaler import TSUpscaler
from .nodes.downscaler import TSDownscaler
from .nodes.denoise import TSDenoise
from .nodes.group_mode_toggle import TSGroupModeToggle
from .nodes.rich_note import TSRichNote

OFM_CATEGORY = "OFM FACTORY"

# Меняем зеленую верхнюю подпись у всех нод без правки каждого файла.
for _cls in [
    TSSavePoseDataAsPickle,
    TSLoadPoseDataPickle,
    KPSSmoothPoseDataAndRender,
    LoadVideoBatchListFromDir,
    RenameFilesInDir,
    TSColorMatchSequentialBias,
    PreviewImageNoMetadata,
    TSVideoCombineNoMetadata,
    TSUpscaler,
    TSDownscaler,
    TSDenoise,
    TSGroupModeToggle,
    TSRichNote,
]:
    _cls.CATEGORY = OFM_CATEGORY

NODE_CLASS_MAPPINGS = {
    "OFMFactory_TSSavePoseDataAsPickle": TSSavePoseDataAsPickle,
    "OFMFactory_TSLoadPoseDataPickle": TSLoadPoseDataPickle,
    "OFMFactory_TSPoseDataSmoother": KPSSmoothPoseDataAndRender,
    "OFMFactory_TSLoadVideoBatchListFromDir": LoadVideoBatchListFromDir,
    "OFMFactory_TSRenameFilesInDir": RenameFilesInDir,
    "OFMFactory_TSColorMatch": TSColorMatchSequentialBias,
    "OFMFactory_TSPreviewImageNoMetadata": PreviewImageNoMetadata,
    "OFMFactory_TSVideoCombineNoMetadata": TSVideoCombineNoMetadata,
    "OFMFactory_TSUpscaler": TSUpscaler,
    "OFMFactory_TSDownscaler": TSDownscaler,
    "OFMFactory_TSDenoise": TSDenoise,
    "OFMFactory_TSGroupModeToggle": TSGroupModeToggle,
    "OFMFactory_TSRichNote": TSRichNote,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "OFMFactory_TSSavePoseDataAsPickle": "OFM Factory Save Pose Data (PKL)",
    "OFMFactory_TSLoadPoseDataPickle": "OFM Factory Load Pose Data (PKL)",
    "OFMFactory_TSPoseDataSmoother": "OFM Factory Pose Data Smoother",
    "OFMFactory_TSLoadVideoBatchListFromDir": "OFM Factory Load Video Batch List From Dir",
    "OFMFactory_TSRenameFilesInDir": "OFM Factory Rename Files In Dir",
    "OFMFactory_TSColorMatch": "OFM Factory Color Match",
    "OFMFactory_TSPreviewImageNoMetadata": "OFM Factory Preview Image No Metadata",
    "OFMFactory_TSVideoCombineNoMetadata": "OFM Factory Video Combine No Metadata",
    "OFMFactory_TSUpscaler": "OFM Factory Upscaler",
    "OFMFactory_TSDownscaler": "OFM Factory Downscaler",
    "OFMFactory_TSDenoise": "OFM Factory Denoise",
    "OFMFactory_TSGroupModeToggle": "OFM Factory Group Mode Toggle",
    "OFMFactory_TSRichNote": "OFM Factory Rich Note",
}

WEB_DIRECTORY = "web"
