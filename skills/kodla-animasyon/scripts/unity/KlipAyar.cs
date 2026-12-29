// Unity 6000.6'da Generic ve Humanoid rig ile denendi. Assets/Editor icine koy. FBX'in yaninda ayni adli .json varsa (anim.py fbx_klipler yazar) klip ayarlarini oradan alir:
// dongu bayragi, kok hareketi, olay kareleri. Json'i FBX'ten ONCE kopyala, yoksa FBX'e sag tik > Reimport.
using System.IO; using System.Linq; using UnityEditor; using UnityEngine;
public class KlipAyar : AssetPostprocessor
{
    [System.Serializable] class Olay { public string ad; public float kare; }
    [System.Serializable] class Klip { public string ad; public bool dongu; public bool kok; public int kare; public int fps; public float hiz; public Olay[] olay; }
    [System.Serializable] class Dosya { public Klip[] klipler; }
    static bool Kok(Klip k) { return k.kok || k.ad.Contains("_RM_"); }      // json'daki kok bayragi yeter; eski json'larda ad
    static Dosya Oku(string varlik) { return JsonUtility.FromJson<Dosya>(File.ReadAllText(Path.ChangeExtension(varlik, ".json"))); }
    public override uint GetVersion() { return 7; }
    void OnPreprocessModel()
    {
        if (!File.Exists(Path.ChangeExtension(assetPath, ".json"))) return; var m = (ModelImporter)assetImporter;
        if (m.animationType == ModelImporterAnimationType.Generic && m.avatarSetup == ModelImporterAvatarSetup.NoAvatar) m.avatarSetup = ModelImporterAvatarSetup.CreateFromThisModel;     // kok hareketi avatar ister
        if (m.animationType == ModelImporterAnimationType.Human)
        {   // Unity kol ve bacak burulmasinin yarisini alt kemige kaydirir (0.5): yerde yatan kol 13 cm kayar. Burulma ust kemikte kalsin. Elle degistirilmis degere dokunmaz
            var h = m.humanDescription; bool d = false; if (Mathf.Approximately(h.upperArmTwist, .5f)) { h.upperArmTwist = 1; d = true; } if (Mathf.Approximately(h.lowerArmTwist, .5f)) { h.lowerArmTwist = 0; d = true; }
            if (Mathf.Approximately(h.upperLegTwist, .5f)) { h.upperLegTwist = 1; d = true; } if (Mathf.Approximately(h.lowerLegTwist, .5f)) { h.lowerLegTwist = 0; d = true; } if (d) m.humanDescription = h;
        }
    }
    void OnPreprocessAnimation()
    {
        var yol = Path.ChangeExtension(assetPath, ".json"); if (!File.Exists(yol)) return;
        var d = JsonUtility.FromJson<Dosya>(File.ReadAllText(yol)); if (d == null || d.klipler == null) return;
        var m = (ModelImporter)assetImporter; m.animationCompression = ModelImporterAnimationCompression.Off;      // once birebir gor; sonra Optimal dene
        var C = m.defaultClipAnimations; int bulunan = 0;
        foreach (var c in C)
        {
            var k = d.klipler.FirstOrDefault(x => c.takeName == x.ad || c.takeName.EndsWith("|" + x.ad)); if (k == null) continue;
            bulunan++; c.name = k.ad; c.loopTime = k.dongu; c.loopPose = false;                                    // dongu Blender'da kapandi; loopPose ayagi kaydirabilir
            bool kok = Kok(k); c.lockRootPositionXZ = !kok; c.lockRootHeightY = true; c.lockRootRotation = true;
            c.keepOriginalPositionXZ = c.keepOriginalPositionY = c.keepOriginalOrientation = true;
            if (k.olay != null) c.events = k.olay.Select(o => new AnimationEvent { functionName = "KlipOlay", stringParameter = o.ad, time = Mathf.Clamp01(o.kare / k.kare), messageOptions = SendMessageOptions.DontRequireReceiver }).ToArray();
        }
        if (m.animationType == ModelImporterAnimationType.Generic)
        {   // yerdeki "Root" kemigi kok hareketini tasir; Animator'da Apply Root Motion aciksa karakter ilerler, kapaliysa yerinde oynar
            var kn = m.transformPaths.FirstOrDefault(x => x == "Root" || x.EndsWith("/Root")); if (kn != null) m.motionNodeName = kn; else if (d.klipler.Any(Kok)) Debug.LogWarning(assetPath + ": Root kemigi yok, kok hareketi calismaz");
        }
        if (m.animationType == ModelImporterAnimationType.Human) { m.motionNodeName = ""; EkKemikler(m, C); }     // Generic'ten Humanoid'e gecince eski kok dugumu kalir, karakteri yatirir
        m.clipAnimations = C; if (bulunan != d.klipler.Length) Debug.LogWarning(assetPath + ": " + bulunan + "/" + d.klipler.Length + " klip eslesti");
    }
    // Humanoid yalniz insan kemiklerini alir; Silah, Sarjor, ara kemik, yuz kemigi maskede acilmazsa hareketleri atilir (sarjor elde degil silahta kalir).
    // Hips'in ustu (Root, iskelet nesnesi) kapali kalir: yolu zaten kok hareketi tasir, acilirsa karakter iki kat gider.
    static void EkKemikler(ModelImporter m, ModelImporterClipAnimation[] C)
    {
        var yollar = m.transformPaths; var h = yollar.FirstOrDefault(x => x == "Hips" || x.EndsWith("/Hips")); if (h == null) { Debug.LogWarning(m.assetPath + ": Hips yok, ek kemiklerin hareketi alinmadi"); return; }
        var k = new AvatarMask { transformCount = yollar.Length }; for (int i = 0; i < (int)AvatarMaskBodyPart.LastBodyPart; i++) k.SetHumanoidBodyPartActive((AvatarMaskBodyPart)i, true);
        for (int i = 0; i < yollar.Length; i++) { k.SetTransformPath(i, yollar[i]); k.SetTransformActive(i, yollar[i].StartsWith(h + "/")); }
        foreach (var c in C) { c.maskType = ClipAnimationMaskType.CreateFromThisModel; c.ConfigureClipFromMask(k); } Object.DestroyImmediate(k);
    }
    // Blender FBX'inde iskelet nesnesi -90 derece donuktur ve Unity kok hareketini bu donusu saymadan uygular: karakter ileri degil YERE gider. Kok egrilerini dogru eksene cevirir.
    void OnPostprocessAnimation(GameObject go, AnimationClip c)
    {
        if (!File.Exists(Path.ChangeExtension(assetPath, ".json"))) return; var mi = (ModelImporter)assetImporter; if (mi.animationType != ModelImporterAnimationType.Generic) return; var kn = mi.motionNodeName; if (string.IsNullOrEmpty(kn) || !kn.Contains("/")) return;
        var ust = go.transform.Find(kn.Substring(0, kn.LastIndexOf('/'))); if (ust == null) return; var R = Quaternion.Inverse(go.transform.rotation) * ust.rotation; if (Quaternion.Angle(R, Quaternion.identity) < .01f) return;
        EditorCurveBinding B(string n) { return EditorCurveBinding.FloatCurve("", typeof(Animator), n); }
        var T = new[] { "x", "y", "z" }.Select(x => AnimationUtility.GetEditorCurve(c, B("MotionT." + x))).ToArray(); var Q = new[] { "x", "y", "z", "w" }.Select(x => AnimationUtility.GetEditorCurve(c, B("MotionQ." + x))).ToArray();
        if (T.Any(x => x == null) || Q.Any(x => x == null)) { Debug.LogWarning(assetPath + " " + c.name + ": kok egrisi bulunamadi"); return; }
        var kl = Oku(assetPath)?.klipler?.FirstOrDefault(x => x.ad == c.name); if (kl == null || !Kok(kl)) { foreach (var b in AnimationUtility.GetCurveBindings(c).Where(x => x.path == "" && x.propertyName.StartsWith("Motion")).ToArray()) AnimationUtility.SetEditorCurve(c, b, AnimationCurve.Constant(0, c.length, AnimationUtility.GetEditorCurve(c, b).Evaluate(0))); return; }     // yerinde klip (ziplama yukselmesi dahil) kemikte kalir, karakteri tasimaz
        int n = Mathf.RoundToInt(c.length * c.frameRate); var t2 = T.Select(_ => new AnimationCurve()).ToArray(); var q2 = Q.Select(_ => new AnimationCurve()).ToArray();
        for (int f = 0; f <= n; f++) { float z = f / c.frameRate; var v = R * new Vector3(T[0].Evaluate(z), T[1].Evaluate(z), T[2].Evaluate(z)); var q = R * new Quaternion(Q[0].Evaluate(z), Q[1].Evaluate(z), Q[2].Evaluate(z), Q[3].Evaluate(z)) * Quaternion.Inverse(R); for (int i = 0; i < 3; i++) t2[i].AddKey(new Keyframe(z, v[i])); for (int i = 0; i < 4; i++) q2[i].AddKey(new Keyframe(z, q[i])); }
        for (int k = 0; k < 7; k++) { var e = k < 3 ? t2[k] : q2[k - 3]; for (int i = 0; i < e.length; i++) { AnimationUtility.SetKeyLeftTangentMode(e, i, AnimationUtility.TangentMode.Linear); AnimationUtility.SetKeyRightTangentMode(e, i, AnimationUtility.TangentMode.Linear); } AnimationUtility.SetEditorCurve(c, B(k < 3 ? "MotionT." + "xyz"[k] : "MotionQ." + "xyzw"[k - 3]), e); }
        // Yol artik MotionT'de. Kemik de ilerlerse govde iki kat gider: Root kemiginin kendi egrisi ilk karesinde sabitlenir.
        foreach (var b in AnimationUtility.GetCurveBindings(c).Where(x => x.path == kn && (x.propertyName.StartsWith("m_LocalPosition") || x.propertyName.StartsWith("m_LocalRotation"))).ToArray()) { float v = AnimationUtility.GetEditorCurve(c, b).Evaluate(0); AnimationUtility.SetEditorCurve(c, b, AnimationCurve.Constant(0, c.length, v)); }
    }
}
