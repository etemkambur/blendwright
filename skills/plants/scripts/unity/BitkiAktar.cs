// Unity 6000.6.10'da denendi (2026-12-23). Editor klasorune koy. Yalniz yolunda /Bitki/ gecen dosyalara dokunur.
using UnityEditor; using UnityEngine;
class BitkiAktar : AssetPostprocessor {
    bool Bizim => assetPath.Contains("/Bitki/");
    void OnPreprocessModel() {
        if (!Bizim) return; var m = (ModelImporter)assetImporter;
        m.importNormals = ModelImporterNormals.Import;                 // hacim normali; Calculate siler
        m.importTangents = ModelImporterTangents.CalculateMikk;        // kabuk normal map icin
        m.bakeAxisConversion = false; m.useFileScale = true;           // FBX bake_space_transform=True ile yazildi
        m.animationType = ModelImporterAnimationType.None; m.importAnimation = false; m.importCameras = false; m.importLights = false; m.isReadable = false; m.generateSecondaryUV = false;
    }
    void OnPreprocessTexture() {
        if (!Bizim) return; var t = (TextureImporter)assetImporter;
        if (assetPath.EndsWith("_normal.png")) { t.textureType = TextureImporterType.NormalMap; return; }
        if (assetPath.Contains("atlas")) { t.alphaIsTransparency = false; t.mipMapsPreserveCoverage = true; t.alphaTestReferenceValue = 0.5f; t.wrapMode = TextureWrapMode.Clamp; }   // RGB zaten disa tasirildi
    }
}
