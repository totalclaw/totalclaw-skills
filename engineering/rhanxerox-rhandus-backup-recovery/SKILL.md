---
name: backup-recovery
description: 使用 rClone 实现 OpenClaw 的备份和恢复自动化。每日备份到 Google 云端硬盘，每 20 天轮换一次。
description_en: "Automate backup and recovery of OpenClaw using rClone. Daily backups to Google Drive, rotated every 20 days."
description_ar: "أتمتة النسخ الاحتياطي والاسترداد لـ OpenClaw باستخدام rClone. نسخ احتياطية يومية إلى Google Drive، بالتناوب كل 20 يومًا."
description_ms: "Gunakan rClone untuk mengautomasikan sandaran dan pemulihan OpenClaw. Sandaran harian ke Google Drive, diputar setiap 20 hari."
description_vi: "Tự động hóa sao lưu và khôi phục OpenClaw bằng rClone. Sao lưu hàng ngày lên Google Drive, luân chuyển mỗi 20 ngày."
metadata:
  openclaw:
    emoji: "🔄"
    ui:
      color: "#4CAF50"
      icon: "backup"
  author: "Rhandus Malpica"
  website: "https://tiklick.com"
  license: "MIT"
---

# Backup & Recovery Automation

Sistema automatizado de backup y recuperación para OpenClaw usando rClone. Backups diarios a Google Drive con rotación de 20 días.

## 🎯 Reglas de Backup (Definidas por Rhandus)

### **Frecuencia y Destino:**
- **Diario:** Un backup completo cada día
- **Destino:** Google Drive de `TU_EMAIL_GOOGLE_DRIVE`
- **Historial:** 20 días continuos máximo
- **Rotación:** Día 21 → Elimina día 1
- **No acumulación:** Solo 20 backups siempre

### **Estructura de Backups:**
```
Google Drive:/OpenClaw-Backups/
├── backup-2026-02-19/          # Más reciente
├── backup-2026-02-18/
├── ...
├── backup-2026-01-31/          # Día 20
└── backup-2026-01-30/          # Se elimina al crear nuevo
```

## 📋 Características

### **Nivel 1 (Base):**
- ✅ **Backup diario automático** (03:00 AM)
- ✅ **Rotación 20 días** automática
- ✅ **Verificación integridad** (checksums)
- ✅ **Logging completo** con alertas
- ✅ **Configuración rClone** para Google Drive

### **Nivel 2 (Avanzado):**
- 🔄 **Recuperación asistida** (CLI interactivo)
- 📊 **Dashboard visualización** estado backups
- 📧 **Reportes automáticos** (éxito/fallo)
- 🔐 **Cifrado opcional** (end-to-end)
- ⚡ **Backup incremental** para velocidad

### **Nivel 3 (Inteligente):**
- 🧠 **Detección cambios importantes**
- ⏰ **Schedule inteligente** (bajo uso sistema)
- 📈 **Análisis espacio** y optimización
- 🔗 **Integración multi-cloud** (Drive + alternativas)
- 🤖 **Auto-recovery** para fallos críticos

## 🚀 Uso

### **Comandos Principales:**

#### `backup run`
Ejecutar backup manualmente.

```bash
# Backup completo ahora
backup run --full

# Backup solo cambios (incremental)
backup run --incremental

# Backup específico de configuración
backup run --config-only

# Forzar rotación (eliminar >20 días)
backup run --force-rotate
```

#### `backup status`
Ver estado de backups.

```bash
# Estado actual
backup status

# Listar backups disponibles
backup status --list

# Verificar integridad
backup status --verify

# Espacio utilizado
backup status --space
```

#### `backup recover`
Recuperar desde backup.

```bash
# Listar disponibles para recuperación
backup recover --list

# Recuperar backup específico
backup recover --date 2026-02-19

# Recuperar archivo específico
backup recover --file /workspace/MEMORY.md --date 2026-02-18

# Recuperar configuración OpenClaw
backup recover --config
```

#### `backup config`
Gestionar configuración.

```bash
# Mostrar configuración actual
backup config --show

# Probar conexión Google Drive
backup config --test

# Actualizar credenciales
backup config --update-credentials

# Cambiar schedule
backup config --schedule "0 3 * * *"
```

## ⚙️ Configuración

### **Archivos a Incluir en Backup:**

#### **Críticos (Siempre):**
```
/home/rhandus/.openclaw/
├── openclaw.json              # Configuración principal
├── agents/                    # Configuraciones agentes
├── sessions/                  # Sesiones activas
└── workspace/                 # Workspace (symlink)
```

#### **Workspace (Excluyendo innecesarios):**
```
/workspace/
├── MEMORY.md                  # Memoria a largo plazo
├── AGENTS.md                  # Configuración agentes
├── SOUL.md                    # Personalidad
├── IDENTITY.md                # Identidad
├── USER.md                    # Información usuario
├── TOOLS.md                   # Herramientas locales
├── HEARTBEAT.md               # Tareas periódicas
├── skills/                    # Todos los skills
├── openclaw.backup.json       # Backup configuración
└── .openclaw_contacts.env     # Contactos alertas
```

#### **Excluidos (No backup):**
```
**/node_modules/
**/.git/
**/dist/
**/build/
**/vendor/
*.log
*.tmp
*.cache
```

### **Variables de Entorno:**
```bash
BACKUP_DRIVE_REMOTE="tiklick-drive"
BACKUP_SOURCE="/home/rhandus/.openclaw /workspace"
BACKUP_EXCLUDE="**/node_modules/ **/.git/"
BACKUP_RETENTION_DAYS=20
BACKUP_SCHEDULE="0 3 * * *"  # 03:00 AM diario
BACKUP_LOG_FILE="/var/log/openclaw_backup.log"
BACKUP_ALERT_ON_FAILURE=true
```

## 🔧 Integración con rClone

### **Configuración rClone:**
```bash
# Crear configuración
rclone config create tiklick-drive drive \
  client_id "YOUR_CLIENT_ID" \
  client_secret "YOUR_CLIENT_SECRET" \
  scope "drive.file" \
  root_folder_id "YOUR_ROOT_FOLDER_ID"

# Probar conexión
rclone lsd tiklick-drive:

# Crear carpeta backups
rclone mkdir tiklick-drive:OpenClaw-Backups
```

### **Comando Backup Básico:**
```bash
rclone sync \
  --progress \
  --exclude "**/node_modules/" \
  --exclude "**/.git/" \
  --exclude "*.log" \
  --backup-dir "tiklick-drive:OpenClaw-Backups/backup-$(date +%Y-%m-%d)" \
  /home/rhandus/.openclaw \
  tiklick-drive:OpenClaw-Backups/current
```

## 🎯 Ejemplos para Tiklick

### **Backup Diario Automático:**
```bash
# Script ejecutado por cron a las 03:00 AM
backup run --full --rotate --notify
```

### **Verificación Semanal:**
```bash
# Domingo a las 04:00 AM
backup status --verify --report
```

### **Recuperación Rápida:**
```bash
# Recuperar configuración crítica
backup recover --config --date $(date -d "yesterday" +%Y-%m-%d)

# Recuperar skill específico
backup recover --file /workspace/skills/alerting-system --date 2026-02-19
```

### **Monitoreo Espacio:**
```bash
# Alertar si espacio > 80%
backup status --space --alert-if-over 80
```

## 📊 Métricas y Monitoreo

### **Métricas a Seguir:**
- **Tiempo backup:** < 15 minutos
- **Tasa éxito:** > 99%
- **Espacio utilizado:** < 50GB
- **Rotación correcta:** 20 backups exactos
- **Integridad verificada:** 100% de backups

### **Dashboard de Estado:**
- **Backups últimos 20 días** (verde/rojo)
- **Espacio utilizado** en Drive
- **Tiempo último backup**
- **Estado verificación integridad**
- **Próxima rotación programada**

## 🛡️ Seguridad

### **Protección de Datos:**
- **Acceso restringido:** Solo `TU_EMAIL_GOOGLE_DRIVE`
- **Cifrado opcional:** rClone crypt backend
- **Logs seguros:** Sin datos sensibles
- **Auditoría:** Registro completo de operaciones

### **Recuperación de Desastres:**
1. **Backup corrupto:** Usar penúltimo backup
2. **Drive inaccesible:** Alertar inmediatamente
3. **Sistema caído:** Recovery desde último backup verificado
4. **Credenciales comprometidas:** Rotar inmediatamente

## 🔄 Mantenimiento

### **Diario:**
- Verificar éxito backup nocturno
- Revisar logs en busca de errores
- Confirmar rotación correcta (20 backups)

### **Semanal:**
- Verificar integridad todos los backups
- Limpiar logs antiguos (>30 días)
- Revisar espacio disponible en Drive

### **Mensual:**
- Auditoría completa del sistema
- Prueba de recuperación completa
- Actualización rClone y dependencias
- Revisión y ajuste de exclusiones

## 🚨 Plan de Implementación

### **Semana 1: Base (Actual)**
- Configuración rClone y Google Drive
- Script backup básico con rotación 20 días
- Sistema logging y alertas
- Testing inicial

### **Semana 2: Avanzado**
- CLI interactivo para recuperación
- Dashboard visualización estado
- Reportes automáticos por email
- Integración con sistema de alertas

### **Semana 3: Inteligente**
- Backup incremental inteligente
- Detección cambios importantes
- Auto-recovery para fallos
- Optimización espacio y velocidad

---

**Estado:** 🟢 PRODUCCIÓN (v1.0.0)  
**Autor:** Rhandus Malpica  
**Empresa:** Tiklick  
**Website:** https://tiklick.com  
**Licencia:** MIT  
**Publicado en ClawHub:** 2026-02-20

---

## 中文说明

# 备份与恢复自动化

使用 rClone 为 OpenClaw 实现的自动化备份与恢复系统。每日备份到 Google Drive，并按 20 天轮换。

## 🎯 备份规则（由 Rhandus 定义）

### **频率与目标：**
- **每日：** 每天进行一次完整备份
- **目标：** `TU_EMAIL_GOOGLE_DRIVE` 的 Google Drive
- **历史：** 最多连续 20 天
- **轮换：** 第 21 天 → 删除第 1 天
- **不累积：** 始终仅保留 20 个备份

### **备份结构：**
```
Google Drive:/OpenClaw-Backups/
├── backup-2026-02-19/          # Más reciente
├── backup-2026-02-18/
├── ...
├── backup-2026-01-31/          # Día 20
└── backup-2026-01-30/          # Se elimina al crear nuevo
```

## 📋 特性

### **第 1 级（基础）：**
- ✅ **每日自动备份**（凌晨 03:00）
- ✅ **20 天自动轮换**
- ✅ **完整性校验**（校验和）
- ✅ **完整日志记录**及告警
- ✅ **rClone 配置**用于 Google Drive

### **第 2 级（进阶）：**
- 🔄 **辅助恢复**（交互式 CLI）
- 📊 **可视化仪表盘**展示备份状态
- 📧 **自动报告**（成功/失败）
- 🔐 **可选加密**（端到端）
- ⚡ **增量备份**以提升速度

### **第 3 级（智能）：**
- 🧠 **重要变更检测**
- ⏰ **智能调度**（系统低使用时段）
- 📈 **空间分析**与优化
- 🔗 **多云集成**（Drive + 替代方案）
- 🤖 **自动恢复**应对严重故障

## 🚀 使用

### **主要命令：**

#### `backup run`
手动执行备份。

```bash
# Backup completo ahora
backup run --full

# Backup solo cambios (incremental)
backup run --incremental

# Backup específico de configuración
backup run --config-only

# Forzar rotación (eliminar >20 días)
backup run --force-rotate
```

#### `backup status`
查看备份状态。

```bash
# Estado actual
backup status

# Listar backups disponibles
backup status --list

# Verificar integridad
backup status --verify

# Espacio utilizado
backup status --space
```

#### `backup recover`
从备份中恢复。

```bash
# Listar disponibles para recuperación
backup recover --list

# Recuperar backup específico
backup recover --date 2026-02-19

# Recuperar archivo específico
backup recover --file /workspace/MEMORY.md --date 2026-02-18

# Recuperar configuración OpenClaw
backup recover --config
```

#### `backup config`
管理配置。

```bash
# Mostrar configuración actual
backup config --show

# Probar conexión Google Drive
backup config --test

# Actualizar credenciales
backup config --update-credentials

# Cambiar schedule
backup config --schedule "0 3 * * *"
```

## ⚙️ 配置

### **需纳入备份的文件：**

#### **关键（始终备份）：**
```
/home/rhandus/.openclaw/
├── openclaw.json              # Configuración principal
├── agents/                    # Configuraciones agentes
├── sessions/                  # Sesiones activas
└── workspace/                 # Workspace (symlink)
```

#### **Workspace（排除不必要项）：**
```
/workspace/
├── MEMORY.md                  # Memoria a largo plazo
├── AGENTS.md                  # Configuración agentes
├── SOUL.md                    # Personalidad
├── IDENTITY.md                # Identidad
├── USER.md                    # Información usuario
├── TOOLS.md                   # Herramientas locales
├── HEARTBEAT.md               # Tareas periódicas
├── skills/                    # Todos los skills
├── openclaw.backup.json       # Backup configuración
└── .openclaw_contacts.env     # Contactos alertas
```

#### **已排除（不备份）：**
```
**/node_modules/
**/.git/
**/dist/
**/build/
**/vendor/
*.log
*.tmp
*.cache
```

### **环境变量：**
```bash
BACKUP_DRIVE_REMOTE="tiklick-drive"
BACKUP_SOURCE="/home/rhandus/.openclaw /workspace"
BACKUP_EXCLUDE="**/node_modules/ **/.git/"
BACKUP_RETENTION_DAYS=20
BACKUP_SCHEDULE="0 3 * * *"  # 03:00 AM diario
BACKUP_LOG_FILE="/var/log/openclaw_backup.log"
BACKUP_ALERT_ON_FAILURE=true
```

## 🔧 与 rClone 集成

### **rClone 配置：**
```bash
# Crear configuración
rclone config create tiklick-drive drive \
  client_id "YOUR_CLIENT_ID" \
  client_secret "YOUR_CLIENT_SECRET" \
  scope "drive.file" \
  root_folder_id "YOUR_ROOT_FOLDER_ID"

# Probar conexión
rclone lsd tiklick-drive:

# Crear carpeta backups
rclone mkdir tiklick-drive:OpenClaw-Backups
```

### **基础备份命令：**
```bash
rclone sync \
  --progress \
  --exclude "**/node_modules/" \
  --exclude "**/.git/" \
  --exclude "*.log" \
  --backup-dir "tiklick-drive:OpenClaw-Backups/backup-$(date +%Y-%m-%d)" \
  /home/rhandus/.openclaw \
  tiklick-drive:OpenClaw-Backups/current
```

## 🎯 Tiklick 示例

### **每日自动备份：**
```bash
# Script ejecutado por cron a las 03:00 AM
backup run --full --rotate --notify
```

### **每周校验：**
```bash
# Domingo a las 04:00 AM
backup status --verify --report
```

### **快速恢复：**
```bash
# Recuperar configuración crítica
backup recover --config --date $(date -d "yesterday" +%Y-%m-%d)

# Recuperar skill específico
backup recover --file /workspace/skills/alerting-system --date 2026-02-19
```

### **空间监控：**
```bash
# Alertar si espacio > 80%
backup status --space --alert-if-over 80
```

## 📊 指标与监控

### **需跟踪的指标：**
- **备份时间：** < 15 分钟
- **成功率：** > 99%
- **使用空间：** < 50GB
- **轮换正确：** 恰好 20 个备份
- **完整性已验证：** 100% 的备份

### **状态仪表盘：**
- **近 20 天备份**（绿/红）
- **Drive 中已使用空间**
- **上次备份时间**
- **完整性校验状态**
- **下次计划轮换**

## 🛡️ 安全

### **数据保护：**
- **受限访问：** 仅 `TU_EMAIL_GOOGLE_DRIVE`
- **可选加密：** rClone crypt 后端
- **安全日志：** 不含敏感数据
- **审计：** 操作的完整记录

### **灾难恢复：**
1. **备份损坏：** 使用倒数第二个备份
2. **Drive 不可访问：** 立即告警
3. **系统宕机：** 从最近一次已验证的备份恢复
4. **凭据泄露：** 立即轮换

## 🔄 维护

### **每日：**
- 校验夜间备份是否成功
- 检查日志以排查错误
- 确认轮换正确（20 个备份）

### **每周：**
- 校验所有备份的完整性
- 清理旧日志（>30 天）
- 检查 Drive 上的可用空间

### **每月：**
- 对系统进行完整审计
- 完整恢复测试
- 更新 rClone 及依赖
- 复查并调整排除项

## 🚨 实施计划

### **第 1 周：基础（当前）**
- 配置 rClone 和 Google Drive
- 带 20 天轮换的基础备份脚本
- 日志与告警系统
- 初步测试

### **第 2 周：进阶**
- 用于恢复的交互式 CLI
- 状态可视化仪表盘
- 通过邮件自动报告
- 与告警系统集成

### **第 3 周：智能**
- 智能增量备份
- 重要变更检测
- 故障自动恢复
- 空间与速度优化

---

**状态：** 🟢 生产环境 (v1.0.0)  
**作者：** Rhandus Malpica  
**公司：** Tiklick  
**网站：** https://tiklick.com  
**许可证：** MIT  
**发布于 ClawHub：** 2026-02-20