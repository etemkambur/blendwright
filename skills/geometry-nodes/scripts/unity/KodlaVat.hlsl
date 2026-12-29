#ifndef BLENDWRIGHT_VAT_INCLUDED
#define BLENDWRIGHT_VAT_INCLUDED
#include "Packages/com.unity.render-pipelines.core/ShaderLibrary/Texture.hlsl"
// Yumusak VAT. uvVat = ikinci UV kanali (Unity'de TEXCOORD1 / UV1). Sayilar <ad>_vat.json'dan. dongu=1: basa sarar, 0: son karede durur.
void VatYumusak_float(UnityTexture2D Tex, float2 uvVat, float3 PosOS, float Kare, float KareSay, float Satir, float3 Min, float3 Aralik, float Dongu, out float3 Pos, out float3 Nrm)
{
    float2 boy = Tex.texelSize.zw; float f = Dongu > .5 ? Kare - KareSay * floor(Kare / KareSay) : clamp(Kare, 0, KareSay - 1);
    float f0 = min(floor(f), KareSay - 1), f1 = Dongu > .5 ? fmod(f0 + 1, KareSay) : min(f0 + 1, KareSay - 1), a = f - f0;
    int2 p = int2(floor(uvVat * boy)), p0 = int2(p.x, p.y - int(f0 * Satir)), p1 = int2(p.x, p.y - int(f1 * Satir)), y = int2(0, int(boy.y) / 2);
    float3 d = lerp(LOAD_TEXTURE2D_LOD(Tex.tex, p0, 0).xyz, LOAD_TEXTURE2D_LOD(Tex.tex, p1, 0).xyz, a), n = lerp(LOAD_TEXTURE2D_LOD(Tex.tex, p0 - y, 0).xyz, LOAD_TEXTURE2D_LOD(Tex.tex, p1 - y, 0).xyz, a);
    Pos = PosOS + d * Aralik + Min; Nrm = normalize(n * 2 - 1);
}
#endif
