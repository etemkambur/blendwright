using System.IO; using UnityEditor; using UnityEngine; using UnityEditor.Rendering.Universal.ShaderGUI;
/// blendwright:materials dokularindan URP Lit malzemesi kurar. Assets icinde bir Editor klasorune koy.
/// Kullanim: Project'te Ad_Base.png dosyalarini sec -> Assets > Kodla > Dokudan malzeme kur. Koddan: MalzemeKur.Kur("Assets/Model/Lamba_Base.png").
/// Dosya adina bakar: _Normal, _Maske, _Isik varsa baglar. Base'de alfa varsa cam (saydam) kurar. Normal yoksa stilize sayar: Occlusion bos kalir.
public static class MalzemeKur {
    [MenuItem("Assets/Blendwright/Dokudan malzeme kur")] static void Menu() { foreach (var o in Selection.objects) { var y = AssetDatabase.GetAssetPath(o); if (y.EndsWith("_Base.png")) Debug.Log("malzeme " + AssetDatabase.GetAssetPath(Kur(y))); } }
    static Texture2D Doku(string y, bool srgb, bool normal = false) {
        var t = AssetImporter.GetAtPath(y) as TextureImporter; if (!t) return null; var tur = normal ? TextureImporterType.NormalMap : TextureImporterType.Default; bool palet = Path.GetFileName(y).Contains("Palet");
        t.textureType = tur; if (!normal) { t.sRGBTexture = srgb; t.alphaSource = TextureImporterAlphaSource.FromInput; t.alphaIsTransparency = false; } if (palet) { t.filterMode = FilterMode.Point; t.mipmapEnabled = false; t.textureCompression = TextureImporterCompression.Uncompressed; }
        t.SaveAndReimport(); return AssetDatabase.LoadAssetAtPath<Texture2D>(y); }
    /// isik: 1'de renk Blender'daki gibi; 2-3 bloom'u guclendirir ama turuncu sariya kayar. puruzsuz: gercekci ciltte .7, digerlerinde 1.
    public static Material Kur(string baseYolu, float isik = 1f, float puruzsuz = 1f) {
        string kok = baseYolu.Substring(0, baseYolu.Length - "_Base.png".Length); var B = Doku(kok + "_Base.png", true); var K = Doku(kok + "_Maske.png", false); var N = Doku(kok + "_Normal.png", false, true); var I = Doku(kok + "_Isik.png", true);
        bool cam = ((TextureImporter)AssetImporter.GetAtPath(baseYolu)).DoesSourceTextureHaveAlpha(); string my = kok + ".mat"; var m = AssetDatabase.LoadAssetAtPath<Material>(my); if (!m) { m = new Material(Shader.Find("Universal Render Pipeline/Lit")); AssetDatabase.CreateAsset(m, my); }
        m.SetFloat("_WorkflowMode", 1); m.SetTexture("_BaseMap", B); m.SetColor("_BaseColor", Color.white); m.SetTexture("_MetallicGlossMap", K); m.SetFloat("_Smoothness", puruzsuz); m.SetFloat("_SmoothnessTextureChannel", 0); m.SetTexture("_BumpMap", N); m.SetTexture("_OcclusionMap", N ? K : null);
        m.SetFloat("_Surface", cam ? 1 : 0); m.SetFloat("_Blend", 0); m.SetFloat("_BlendModePreserveSpecular", 1);
        if (I) { m.SetTexture("_EmissionMap", I); m.SetColor("_EmissionColor", Color.white * isik); m.globalIlluminationFlags = MaterialGlobalIlluminationFlags.BakedEmissive; } else { m.SetColor("_EmissionColor", Color.black); m.globalIlluminationFlags = MaterialGlobalIlluminationFlags.EmissiveIsBlack; }
        UnityEditor.BaseShaderGUI.SetMaterialKeywords(m, LitGUI.SetMaterialKeywords);      // anahtar kelime, karistirma ve cizim sirasi: Inspector'un yaptigi is
        EditorUtility.SetDirty(m); AssetDatabase.SaveAssets(); return m; }
}
