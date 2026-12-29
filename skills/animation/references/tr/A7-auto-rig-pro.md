# A7 · Auto-Rig Pro ile animasyon (DENENMEDİ)

Bu skill'in tabloları blendwright:rig'in düz iskeletine yazar. ARP rig'inde **hiçbiri denenmedi**. Aşağısı nottan, notta da eklenti kodundan okundu.

- Koddan `'EXEC_DEFAULT'` çağrılan operatör pencereyi atlar; kare aralığı 0-10'da kalabilir. Aralığı açıkça ver.
- **Düğme adı ile operatör adı ters:** "Bake FK > IK (Arm)" = `pose.arp_bake_arm_ik_to_fk`.
- `ik_fk_switch`: 0 = IK, 1 = FK. Kontroller: kök hareketi `c_traj`, bütün gövde `c_root_master.x`, ayak `c_foot_ik`, kutup `c_leg_pole`, kol `c_arm_fk` / `c_forearm_fk`.
- Mixamo eşlemesi: ön ayar `mixamo_fbx_ik` (kol FK, bacak IK). `mixamo_fk`'de omurga bir kayık.
- Redefine Rest Pose'da Preserve açık: bir kez yapılır, bütün klipler yararlanır.
- Çıkarken istemediğin action'a `act['arp_export'] = False` yaz; etiketsiz olan dışa çıkar.
- NLA kipinde bütün katmanlar tek klip olur; çok klip için kullanma.

**Aynı tabloyu ARP'ye taşımak istersen:** `Karakter.kur` kemiklerin armature uzayındaki yerini verir; `yaz` yerine ARP kontrollerine yazan bir işlev gerekir. Eksen ve duruş farkı önce tek kemikte ölçülür.
