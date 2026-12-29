// VAT okuyan sade URP golgelendirici: isik, golge ve derinlik ayni konumu kullanir. Ornek: bayrak.
Shader "Blendwright/Vat" {
Properties { _BaseMap("Doku", 2D) = "white" {} _BaseColor("Renk", Color) = (1,1,1,1) [NoScaleOffset] _Vat("VAT", 2D) = "black" {} _Min("Min", Vector) = (0,0,0,0) _Aralik("Aralik", Vector) = (1,1,1,0) _KareSay("Kare sayisi", Float) = 48 _Satir("Satir", Float) = 1 _Fps("Fps", Float) = 24 _Kayma("Baslangic karesi", Float) = 0 [Toggle] _Dongu("Dongu", Float) = 1 [Toggle] _Elle("Kareyi elle ver (Kayma)", Float) = 0 }
SubShader { Tags { "RenderPipeline" = "UniversalPipeline" "RenderType" = "Opaque" } Cull Off
HLSLINCLUDE
#pragma target 4.5
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Lighting.hlsl"
#include "KodlaVat.hlsl"
TEXTURE2D(_BaseMap); SAMPLER(sampler_BaseMap); TEXTURE2D(_Vat); SAMPLER(sampler_Vat);
CBUFFER_START(UnityPerMaterial) float4 _BaseMap_ST, _BaseColor, _Vat_ST, _Vat_TexelSize, _Min, _Aralik; float _KareSay, _Satir, _Fps, _Kayma, _Dongu, _Elle; CBUFFER_END
struct G { float4 p : POSITION; float2 uv : TEXCOORD0; float2 v : TEXCOORD1; uint id : SV_VertexID; }; struct F { float4 c : SV_POSITION; float2 uv : TEXCOORD0; float3 n : TEXCOORD1; float3 w : TEXCOORD2; };
void Vat(G g, out float3 p, out float3 n) { VatYumusak_float(UnityBuildTexture2DStructNoScale(_Vat), g.v, g.p.xyz, _Kayma + (_Elle > .5 ? 0 : _Time.y * _Fps), _KareSay, _Satir, _Min.xyz, _Aralik.xyz, _Dongu, p, n); }
F Kose(G g) { float3 p, n; Vat(g, p, n); F f; f.w = TransformObjectToWorld(p); f.n = TransformObjectToWorldNormal(n); f.uv = g.uv * _BaseMap_ST.xy + _BaseMap_ST.zw; f.c = TransformWorldToHClip(f.w); return f; }
ENDHLSL
Pass { Name "Isik" Tags { "LightMode" = "UniversalForward" }
HLSLPROGRAM
#pragma vertex Kose
#pragma fragment Parca
#pragma multi_compile _ _MAIN_LIGHT_SHADOWS _MAIN_LIGHT_SHADOWS_CASCADE _MAIN_LIGHT_SHADOWS_SCREEN
#pragma multi_compile_fragment _ _SHADOWS_SOFT
half4 Parca(F f, bool on : SV_IsFrontFace) : SV_Target { float3 n = normalize(f.n) * (on ? 1 : -1); Light L = GetMainLight(TransformWorldToShadowCoord(f.w)); half3 c = SAMPLE_TEXTURE2D(_BaseMap, sampler_BaseMap, f.uv).rgb * _BaseColor.rgb; return half4(c * (L.color * saturate(dot(n, L.direction)) * L.shadowAttenuation + SampleSH(n)), 1); }
ENDHLSL }
Pass { Name "Golge" Tags { "LightMode" = "ShadowCaster" } ColorMask 0
HLSLPROGRAM
#pragma vertex GKose
#pragma fragment Bos
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Shadows.hlsl"
float3 _LightDirection;
float4 GKose(G g) : SV_POSITION { float3 p, n; Vat(g, p, n); float4 c = TransformWorldToHClip(ApplyShadowBias(TransformObjectToWorld(p), TransformObjectToWorldNormal(n), _LightDirection)); return ApplyShadowClamping(c); }
half4 Bos() : SV_Target { return 0; }
ENDHLSL }
Pass { Name "Derinlik" Tags { "LightMode" = "DepthOnly" } ColorMask R
HLSLPROGRAM
#pragma vertex Kose
#pragma fragment D
half D(F f) : SV_Target { return f.c.z; }
ENDHLSL }
Pass { Name "DerinlikNormal" Tags { "LightMode" = "DepthNormals" }
HLSLPROGRAM
#pragma vertex Kose
#pragma fragment DN
half4 DN(F f, bool on : SV_IsFrontFace) : SV_Target { return half4(normalize(f.n) * (on ? 1 : -1), 0); }
ENDHLSL }
Pass { Name "Olcu" Tags { "LightMode" = "Olcu" } ZTest Always ZWrite Off // deneme: her kose bir piksele kendi konumunu yazar
HLSLPROGRAM
#pragma vertex OKose
#pragma fragment O
struct Q { float4 c : SV_POSITION; float3 p : TEXCOORD0; float s : PSIZE; };
Q OKose(G g) { float3 p, n; Vat(g, p, n); Q q; q.p = p; q.s = 1; float2 e = (float2(g.id % 64, g.id / 64) + .5) / 64 * 2 - 1; q.c = float4(e.x, e.y * _ProjectionParams.x, .5, 1); return q; }
float4 O(Q q) : SV_Target { return float4(q.p, 1); }
ENDHLSL }
} }
