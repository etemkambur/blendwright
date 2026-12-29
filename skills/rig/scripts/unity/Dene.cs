using UnityEngine; using UnityEditor; using UnityEngine.Playables; using UnityEngine.Animations; using System.IO; using System.Linq; using System.Text;
/// Yalniz bos deneme projesinde. unity_dene.py kurar ve calistirir: FBX'i ice alir, her klibin her karesinde her noktayi Blender olcusuyle karsilastirir.
public static class Dene {
    [System.Serializable] class Klip { public string ad; public int bas; public bool ilerler; public int[] kare; public float[] P, N; }
    [System.Serializable] class Json { public string fbx, ag; public bool insan; public float fps; public float[] durus; public int[] bolge; public Klip[] klipler; }
    static StringBuilder s = new StringBuilder(); static void Yaz(string m) { s.AppendLine(m); Debug.Log("SONUC " + m); }
    static Json J;
    public static void Calis() {
        try { Hepsi(); } catch (System.Exception e) { Yaz("HATA " + e); }
        File.WriteAllText("sonuc.txt", s.ToString()); EditorApplication.Exit(0);
    }
    static Vector3 B(float[] p, int i) { return new Vector3(-p[3 * i], p[3 * i + 2], -p[3 * i + 1]); }
    static float[] Kare(Klip q, int k) { int n = q.P.Length / q.kare.Length; return new System.ArraySegment<float>(q.P, k * n, n).ToArray(); }
    static Vector3 Orta; static float Boy; static void Sinir() { var b = new Bounds(B(J.klipler[0].P, 0), Vector3.zero); foreach (var q in J.klipler) for (int i = 0; i < q.P.Length / 3; i++) b.Encapsulate(B(q.P, i)); Orta = b.center; Boy = Mathf.Max(b.size.y, b.size.x, b.size.z); }
    static bool Adi(string al, string ad) { return al == ad || al.EndsWith("|" + ad); }
    static void Hepsi() {
        J = JsonUtility.FromJson<Json>(File.ReadAllText("dene_girdi.json")); Sinir(); QualitySettings.skinWeights = SkinWeights.FourBones; bool tek = J.klipler.Length == 1 && J.klipler[0].ad == "";
        var tn = AssetImporter.GetAtPath("Assets/Deneme/normal.png") as TextureImporter; if (tn) { tn.textureType = TextureImporterType.NormalMap; tn.SaveAndReimport(); }
        foreach (var insan in J.insan ? new[] { false, true } : new[] { false }) {
            string yol = "Assets/Deneme/" + (insan ? "insan_" : "") + J.fbx; var mi = (ModelImporter)AssetImporter.GetAtPath(yol);
            mi.animationType = insan ? ModelImporterAnimationType.Human : ModelImporterAnimationType.Generic; mi.avatarSetup = ModelImporterAvatarSetup.CreateFromThisModel; mi.animationCompression = ModelImporterAnimationCompression.Off; mi.importNormals = ModelImporterNormals.Import; if (!insan) Yaz("sekil normali ayari, Unity varsayilani: " + mi.importBlendShapeNormals); mi.importBlendShapeNormals = ModelImporterNormals.Import; mi.SaveAndReimport();
            // Burma kemigi varsa Humanoid'in kendi on kol burmasi kapatilir; acik kalirsa el donusunun yarisini on kolun kendisi alir
            if (insan && AssetDatabase.LoadAssetAtPath<GameObject>(yol).GetComponentsInChildren<Transform>(true).Any(t => t.name.StartsWith("LowerArmTwist"))) { var hd = mi.humanDescription; hd.lowerArmTwist = 0; mi.humanDescription = hd; mi.SaveAndReimport(); Yaz("Humanoid on kol burmasi (lowerArmTwist) 0"); }
            // Humanoid'de yer degistiren klip: XZ kilidi acik kalir, yol kok hareketi olur (Apply Root Motion). Generic'te yolu Root kemigi tasir
            var ca = mi.defaultClipAnimations; foreach (var c in ca) { var q = tek ? J.klipler[0] : J.klipler.FirstOrDefault(x => Adi(c.takeName, x.ad)); c.name = tek ? "Deneme" : q != null ? q.ad : c.takeName; bool yol_ = insan && q != null && q.ilerler; c.lockRootRotation = c.lockRootPositionXZ = !yol_; c.lockRootHeightY = true; c.keepOriginalOrientation = c.keepOriginalPositionY = c.keepOriginalPositionXZ = true; c.heightFromFeet = false; } mi.clipAnimations = ca; mi.SaveAndReimport();
            var A = AssetDatabase.LoadAllAssetsAtPath(yol); var av = A.OfType<Avatar>().FirstOrDefault(); var klipler = A.OfType<AnimationClip>().Where(c => !c.name.StartsWith("__")).ToArray();
            Yaz($"== {(insan ? "Humanoid" : "Generic")} | avatar gecerli {(av ? av.isValid : false)} insan {(av ? av.isHuman : false)} | {klipler.Length} klip: {string.Join(", ", klipler.Select(c => $"{c.name} {c.length:F3} sn"))}");
            if (klipler.Length != J.klipler.Length) Yaz($"SORUN: FBX'te {klipler.Length} klip var, olcu dosyasinda {J.klipler.Length}");
            if (insan) { mi = (ModelImporter)AssetImporter.GetAtPath(yol); Yaz("eslenen kemik " + mi.humanDescription.human.Length + ": " + string.Join(", ", mi.humanDescription.human.Select(h => h.humanName + "=" + h.boneName))); }
            int[] es = null; var sayfa = new System.Collections.Generic.List<System.Collections.Generic.List<Texture2D>>();
            foreach (var q in J.klipler) {
                var clip = tek ? klipler.First() : klipler.FirstOrDefault(c => c.name == q.ad); if (!clip) { Yaz("SORUN: klip yok " + q.ad); continue; } bool yolda = insan && q.ilerler;
                var go = (GameObject)Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(yol)); var yk = go.AddComponent<YarimKemik>(); yk.Kur(); var an = go.GetComponent<Animator>(); if (!an) an = go.AddComponent<Animator>(); an.avatar = av; an.applyRootMotion = yolda; an.cullingMode = AnimatorCullingMode.AlwaysAnimate;
                var R = go.GetComponentsInChildren<SkinnedMeshRenderer>(); var l0 = R.First(r => r.name == J.ag); foreach (var r in R) if (r != l0) r.enabled = false; l0.updateWhenOffscreen = true;
                if (es == null) { Yaz("kok olcek " + go.transform.localScale + " | " + string.Join(" ", go.GetComponentsInChildren<Transform>().Take(3).Select(t => t.name + " r" + t.localEulerAngles + " s" + t.localScale)) + " | ara kemik " + yk.Sayi); Yaz($"ag nokta {l0.sharedMesh.vertexCount} ucgen {l0.sharedMesh.triangles.Length / 3} kemik {l0.bones.Length} | sinir {l0.bounds.size}"); for (int bi = 0; bi < l0.sharedMesh.blendShapeCount; bi++) { int vn = l0.sharedMesh.vertexCount; var dv = new Vector3[vn]; var dn = new Vector3[vn]; l0.sharedMesh.GetBlendShapeFrameVertices(bi, 0, dv, dn, null); Yaz($"sekil {l0.sharedMesh.GetBlendShapeName(bi)}: konum farki en cok {dv.Max(x => x.magnitude) * 1000:F4} mm, normal farki olan nokta {dn.Count(x => x.magnitude > 1e-3f)}"); } }
                var m = new Material(Shader.Find("Standard")); m.color = new Color(.72f, .5f, .38f); m.SetFloat("_Glossiness", .35f); if (tn) { m.EnableKeyword("_NORMALMAP"); m.SetTexture("_BumpMap", AssetDatabase.LoadAssetAtPath<Texture2D>("Assets/Deneme/normal.png")); } l0.sharedMaterials = l0.sharedMaterials.Select(_ => m).ToArray();
                var g = PlayableGraph.Create(); g.SetTimeUpdateMode(DirectorUpdateMode.Manual); var pl = AnimationClipPlayable.Create(g, clip); pl.SetApplyFootIK(false); AnimationPlayableOutput.Create(g, "a", an).SetSourcePlayable(pl); g.Evaluate(0); go.transform.SetPositionAndRotation(Vector3.zero, Quaternion.identity);
                var bm = new Mesh(); var kareler = new System.Collections.Generic.List<Texture2D>(); int simdi = q.bas; if (!tek) Yaz("-- " + q.ad + (yolda ? " (kok hareketi acik)" : ""));
                for (int k = 0; k < q.kare.Length; k++) {
                    string l = "kare " + q.kare[k]; var bl = Kare(q, k); if (yolda) for (; simdi < q.kare[k]; simdi++) g.Evaluate(1f / J.fps); else { pl.SetTime((q.kare[k] - q.bas) / (double)J.fps); g.Evaluate(); }
                    foreach (var script in new[] { false, true }) {
                        if (script) { for (int bi = 0; bi < l0.sharedMesh.blendShapeCount; bi++) l0.SetBlendShapeWeight(bi, 0); yk.Uygula(); } l0.BakeMesh(bm, true); var M = l0.transform.localToWorldMatrix; var V = bm.vertices.Select(v => M.MultiplyPoint3x4(v)).ToArray();
                        if (es == null) {      // hangi Unity noktasi hangi Blender noktasi: durus pozunda; eski olcu dosyasinda ilk kare durustur
                            bool dr = J.durus != null && J.durus.Length > 0; var b0 = dr ? J.durus : bl; int n = b0.Length / 3; var H = insan || dr ? l0.sharedMesh.vertices.Select(v => M.MultiplyPoint3x4(v)).ToArray() : V; float enk = 0; es = new int[V.Length];
                            for (int i = 0; i < V.Length; i++) { float d = 9e9f; for (int j = 0; j < n; j++) { float u = (B(b0, j) - H[i]).sqrMagnitude; if (u < d) { d = u; es[i] = j; } } enk = Mathf.Max(enk, Mathf.Sqrt(d)); }
                            Yaz($"nokta eslesmesi en uzak {enk * 1000:F2} mm");
                        }
                        var D = V.Select((v, i) => Vector3.Distance(v, B(bl, es[i])) * 1000).OrderBy(x => x).ToArray(); l += $" | {(script ? "betikli" : insan ? "betiksiz" : "pisirilmis")} ort {D.Average():F2} %95 {D[(int)(D.Length * .95)]:F2} en cok {D[^1]:F2} mm";
                        if (q.N != null && q.N.Length > 0) {      // secili noktalarda isik yonu (normal) farki, derece
                            int nb = J.bolge.Length; var yer = J.bolge.Select((b, i) => (b, i)).ToDictionary(x => x.b, x => x.i); var bn = bm.normals; var E = Enumerable.Range(0, V.Length).Where(i => yer.ContainsKey(es[i])).Select(i => Vector3.Angle(M.MultiplyVector(bn[i]), B(q.N, k * nb + yer[es[i]]))).OrderBy(x => x).ToArray();
                            l += $" normal ort {E.Average():F1} %95 {E[(int)(E.Length * .95)]:F1} derece"; if (l0.sharedMesh.blendShapeCount > 0) l += $" sekil {string.Join("/", Enumerable.Range(0, l0.sharedMesh.blendShapeCount).Select(i => l0.GetBlendShapeWeight(i).ToString("F0")))}";
                        }
                    }
                    if (yolda) l += $" | karakter {go.transform.position.ToString("F3")} m"; Yaz(l); kareler.Add(Cek(l0, bm, m));
                }
                g.Destroy(); sayfa.Add(kareler); Object.DestroyImmediate(go);
            }
            Birlestir(sayfa, insan ? "unity_insan.png" : "unity_generic.png");
        }
    }
    static Texture2D Cek(SkinnedMeshRenderer r, Mesh b, Material m) {
        // olculen agin kendisi cizilir: skinning ile olcum ayni sey olur
        r.enabled = false; var o = new GameObject("kopya"); o.AddComponent<MeshFilter>().sharedMesh = b; o.AddComponent<MeshRenderer>().sharedMaterial = m; o.transform.SetPositionAndRotation(r.transform.position, r.transform.rotation); o.transform.localScale = r.transform.lossyScale;
        var c = new GameObject("k").AddComponent<Camera>(); c.orthographic = true; c.orthographicSize = Boy * .62f; c.clearFlags = CameraClearFlags.SolidColor; c.backgroundColor = new Color(.16f, .17f, .2f); c.transform.position = Orta + new Vector3(-3, .4f, 5); c.transform.LookAt(Orta); RenderSettings.ambientMode = UnityEngine.Rendering.AmbientMode.Flat; RenderSettings.ambientLight = new Color(.3f, .32f, .38f);
        var L = new[] { (new Vector3(40, 200, 0), 1.1f), (new Vector3(20, 60, 0), .5f) }.Select(x => { var l = new GameObject("l").AddComponent<Light>(); l.type = LightType.Directional; l.intensity = x.Item2; l.transform.eulerAngles = x.Item1; return l; }).ToArray();
        var rt = new RenderTexture(560, 720, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB) { antiAliasing = 8 }; c.targetTexture = rt; c.Render(); RenderTexture.active = rt; var t = new Texture2D(560, 720, TextureFormat.RGB24, false); t.ReadPixels(new Rect(0, 0, 560, 720), 0, 0); t.Apply(); RenderTexture.active = null;
        foreach (var l in L) Object.DestroyImmediate(l.gameObject); Object.DestroyImmediate(c.gameObject); Object.DestroyImmediate(o); return t;
    }
    static void Birlestir(System.Collections.Generic.List<System.Collections.Generic.List<Texture2D>> S, string yol) { int e = S.Max(x => x.Count), y = S.Count; var t = new Texture2D(560 * e, 720 * y, TextureFormat.RGB24, false); for (int j = 0; j < y; j++) for (int i = 0; i < S[j].Count; i++) t.SetPixels(560 * i, 720 * (y - 1 - j), 560, 720, S[j][i].GetPixels()); t.Apply(); File.WriteAllBytes(yol, t.EncodeToPNG()); }
}
