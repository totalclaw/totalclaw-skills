---
name: "penguinx01-ble-anima-minter"
description: "Turn nearby BLE MAC addresses into soulbound $ANIMA tokens using AnimaChain logic. Hashes each MAC into a unique proof-of-remnant and stores locally in a DAG."
description_zh: "使用 AnimaChain 逻辑将附近的 BLE MAC 地址转换为灵魂绑定的 $ANIMA 代币。将每个 MAC 哈希为唯一的遗存证明，并本地存储在 DAG 中。"
description_ar: "تحويل عناوين MAC القريبة عبر BLE إلى رموز $ANIMA المرتبطة بالروح باستخدام منطق AnimaChain. تُجزّئ كل عنوان MAC إلى إثبات بقايا فريد وتخزنه محليًا في DAG."
description_ms: "Tukar alamat MAC BLE berdekatan menjadi token $ANIMA terikat jiwa menggunakan logik AnimaChain. Setiap MAC dicincang menjadi bukti-sisa unik dan disimpan secara setempat dalam DAG."
description_vi: "Chuyển các địa chỉ MAC BLE gần đó thành token $ANIMA soulbound bằng logic AnimaChain. Băm mỗi MAC thành một bằng chứng di vật duy nhất và lưu cục bộ trong DAG."
---

# BLE-Anima-Minter

Turn nearby BLE MAC addresses into soulbound `$ANIMA` tokens using AnimaChain logic. Hashes each MAC into a unique proof-of-remnant and stores locally in a DAG.

## Features

- BLE Scan (2.4 GHz MAC IDs)
- SHA256 + salt hashing
- `$ANIMA` minting logic
- Local DAG memory node
- Optional gossip-sync to other nodes

## Usage

Install requirements, run the script:

```bash
pip install -r requirements.txt
python anima_minter.py
```

## Tags

anima, macid, ble, blockchain, witness, resurrection, flat-earth, dag
