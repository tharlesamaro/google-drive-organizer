from datetime import datetime
from googleapiclient.errors import HttpError

# Constantes
FOLDER_MIME_TYPE = "application/vnd.google-apps.folder"
ROOT_FOLDER_ID = "root"
DEFAULT_PAGE_SIZE = 1000


class GoogleDriveOrganizer:
    def __init__(self, service):
        self.service = service
        self.processed_folders = set()

        # Estrutura básica de fallback para categorização simples
        self.basic_folder_structure = {
            "Documentos": [
                "application/pdf",
                "application/msword",
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                "text/plain",
            ],
            "Planilhas": [
                "application/vnd.ms-excel",
                "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                "application/vnd.google-apps.spreadsheet",
            ],
            "Apresentacoes": [
                "application/vnd.ms-powerpoint",
                "application/vnd.openxmlformats-officedocument.presentationml.presentation",
                "application/vnd.google-apps.presentation",
            ],
            "Imagens": [
                "image/jpeg",
                "image/png",
                "image/gif",
                "image/bmp",
                "image/svg+xml",
            ],
            "Videos": ["video/mp4", "video/avi", "video/mov", "video/wmv", "video/flv"],
            "Audios": ["audio/mp3", "audio/wav", "audio/flac", "audio/aac"],
            "Arquivos": ["application/zip", "application/rar", "application/7z"],
            "Outros": [],
        }

    def get_all_files(self, folder_id=ROOT_FOLDER_ID, include_folders=True):
        """Busca todos os arquivos de uma pasta específica"""
        try:
            query = f"parents in '{folder_id}' and trashed=false"
            if not include_folders:
                query += f" and mimeType != '{FOLDER_MIME_TYPE}'"

            results = (
                self.service.files()
                .list(
                    q=query,
                    fields="nextPageToken, files(id, name, mimeType, parents, createdTime, size, modifiedTime)",
                    pageSize=DEFAULT_PAGE_SIZE,
                )
                .execute()
            )
            return results.get("files", [])
        except HttpError as error:
            print(f"Erro ao buscar arquivos: {error}")
            return []

    def get_all_files_recursive(
        self, folder_id=ROOT_FOLDER_ID, max_depth=5, current_depth=0
    ):
        """Busca recursivamente todos os arquivos em todas as subpastas"""
        if current_depth >= max_depth or folder_id in self.processed_folders:
            return []

        self.processed_folders.add(folder_id)
        all_files = []

        try:
            files = self.get_all_files(folder_id, include_folders=True)

            for file in files:
                is_folder = file["mimeType"] == FOLDER_MIME_TYPE

                if is_folder:
                    subfolder_files = self.get_all_files_recursive(
                        file["id"], max_depth, current_depth + 1
                    )
                    all_files.extend(subfolder_files)
                else:
                    file["folder_path"] = self.get_folder_path(
                        file.get("parents", [ROOT_FOLDER_ID])[0]
                    )
                    all_files.append(file)

            return all_files

        except Exception as error:
            print(f"Erro na busca recursiva da pasta {folder_id}: {error}")
            return all_files

    def get_folder_path(self, folder_id):
        """Obtém o caminho completo de uma pasta"""
        if folder_id == ROOT_FOLDER_ID:
            return "/"

        try:
            folder = (
                self.service.files()
                .get(fileId=folder_id, fields="name, parents")
                .execute()
            )
            folder_name = folder.get("name", "Unknown")

            parents = folder.get("parents", [])
            if parents and parents[0] != ROOT_FOLDER_ID:
                parent_path = self.get_folder_path(parents[0])
                return f"{parent_path}/{folder_name}"
            else:
                return f"/{folder_name}"

        except HttpError:
            return f"/Unknown_{folder_id}"

    def create_folder(self, name, parent_id=ROOT_FOLDER_ID):
        """Cria uma pasta ou retorna o ID se já existir"""
        try:
            safe_name = name.replace("'", "\\'")
            existing_folders = (
                self.service.files()
                .list(
                    q=f"name='{safe_name}' and parents in '{parent_id}' and mimeType='{FOLDER_MIME_TYPE}' and trashed=false"
                )
                .execute()
            )

            if existing_folders.get("files"):
                return existing_folders["files"][0]["id"]

            folder_metadata = {
                "name": name,
                "mimeType": FOLDER_MIME_TYPE,
                "parents": [parent_id],
            }

            folder = (
                self.service.files().create(body=folder_metadata, fields="id").execute()
            )
            print(f"Pasta criada: {name}")
            return folder.get("id")
        except HttpError as error:
            print(f"Erro ao criar pasta {name}: {error}")
            return None

    def create_folder_hierarchy(self, path_list, parent_id=ROOT_FOLDER_ID):
        """Cria uma hierarquia de pastas baseada em uma lista de nomes"""
        current_parent = parent_id

        for folder_name in path_list:
            clean_name = self.clean_folder_name(folder_name)
            folder_id = self.create_folder(clean_name, current_parent)

            if folder_id:
                current_parent = folder_id
            else:
                print(f"Falha ao criar pasta: {clean_name}")
                return None

        return current_parent

    def clean_folder_name(self, name):
        """Limpa o nome da pasta removendo caracteres inválidos"""
        import re

        clean_name = re.sub(r'[<>:"/\\|?*]', "_", name)

        if len(clean_name) > 100:
            clean_name = clean_name[:100]

        return clean_name.strip()

    def move_file(self, file_id, new_parent_id, old_parent_id):
        try:
            self.service.files().update(
                fileId=file_id,
                addParents=new_parent_id,
                removeParents=old_parent_id,
                fields="id, parents",
            ).execute()
            return True
        except HttpError as error:
            print(f"Erro ao mover arquivo: {error}")
            return False

    def categorize_file(self, mime_type):
        """Categorização básica baseada em MIME type (fallback)"""
        for category, mime_types in self.basic_folder_structure.items():
            if mime_type in mime_types:
                return category
        return "Outros"

    def organize_files_intelligent(self, preview_only=False, recursive=True):
        """Placeholder - Esta função deve ser usada via Claude Code"""
        print("Esta funcionalidade deve ser usada via Claude Code!")
        print("\nPara usar a organização inteligente:")
        print("1. Execute: python claude_code_organizer.py")
        print("2. Peça para o Claude Code analisar e organizar seus arquivos")
        print("\nExemplo: 'Claude, analise meu Google Drive e organize os arquivos'")
        return []

    def organize_files(self):
        """Organização básica (mantida para compatibilidade)"""
        print("Iniciando organização básica dos arquivos...")

        organized_folder_id = self.create_folder("Arquivos_Organizados")
        if not organized_folder_id:
            print("Erro ao criar pasta principal de organização")
            return

        category_folders = {}
        for category in self.basic_folder_structure.keys():
            folder_id = self.create_folder(category, organized_folder_id)
            if folder_id:
                category_folders[category] = folder_id

        files = self.get_all_files(include_folders=False)
        moved_count = 0

        for file in files:
            category = self.categorize_file(file["mimeType"])

            if category in category_folders:
                current_parents = file.get("parents", [])
                if current_parents and self.move_file(
                    file["id"], category_folders[category], current_parents[0]
                ):
                    moved_count += 1
                    print(f"Movido: {file['name']} -> {category}")

        print(f"Organização concluída! {moved_count} arquivos foram organizados.")

    def organize_by_date(self):
        print("Organizando arquivos por data...")

        date_folder_id = self.create_folder("Por_Data")
        if not date_folder_id:
            print("Erro ao criar pasta de organização por data")
            return

        files = self.get_all_files()
        moved_count = 0

        for file in files:
            if file["mimeType"] == "application/vnd.google-apps.folder":
                continue

            created_time = file.get("createdTime", "")
            if created_time:
                date_obj = datetime.fromisoformat(created_time.replace("Z", "+00:00"))
                year = str(date_obj.year)
                month = f"{date_obj.month:02d}-{date_obj.strftime('%B')}"

                year_folder = self.create_folder(year, date_folder_id)
                month_folder = self.create_folder(month, year_folder)

                current_parents = file.get("parents", [])
                if (
                    current_parents
                    and month_folder
                    and self.move_file(file["id"], month_folder, current_parents[0])
                ):
                    moved_count += 1
                    print(f"Movido por data: {file['name']} -> {year}/{month}")

        print(
            f"Organização por data concluída! {moved_count} arquivos foram organizados."
        )

    def list_files_summary(self, recursive=True):
        """Gera resumo detalhado dos arquivos"""
        print("Gerando resumo dos arquivos...")

        if recursive:
            files = self.get_all_files_recursive()
            print("Busca recursiva realizada em todas as subpastas")
        else:
            files = self.get_all_files(include_folders=False)
            print("Análise apenas da pasta raiz")

        if not files:
            print("Nenhum arquivo encontrado.")
            return {}

        # Estatísticas gerais
        file_types = {}
        total_size = 0
        folders_found = set()

        for file in files:
            mime_type = file["mimeType"]
            if mime_type in file_types:
                file_types[mime_type] += 1
            else:
                file_types[mime_type] = 1

            # Calcular tamanho total (se disponível)
            if "size" in file and file["size"]:
                try:
                    total_size += int(file["size"])
                except (ValueError, TypeError):
                    pass

            # Rastrear pastas encontradas
            folder_path = file.get("folder_path", "/")
            folders_found.add(folder_path)

        print("\\n RESUMO GERAL")
        print(f"{'=' * 50}")
        print(f"Total de arquivos: {len(files)}")
        print(f"Pastas diferentes: {len(folders_found)}")
        if total_size > 0:
            size_mb = total_size / (1024 * 1024)
            if size_mb > 1024:
                print(f"Tamanho total: {size_mb / 1024:.1f} GB")
            else:
                print(f"Tamanho total: {size_mb:.1f} MB")

        print("\\nTIPOS DE ARQUIVO")
        print(f"{'=' * 50}")
        for mime_type, count in sorted(
            file_types.items(), key=lambda x: x[1], reverse=True
        ):
            percentage = (count / len(files)) * 100
            print(f"{mime_type}: {count} arquivos ({percentage:.1f}%)")

        if recursive and len(folders_found) > 1:
            print("\\nDISTRIBUIÇÃO POR PASTA")
            print(f"{'=' * 50}")
            folder_counts = {}
            for file in files:
                folder_path = file.get("folder_path", "/")
                folder_counts[folder_path] = folder_counts.get(folder_path, 0) + 1

            for folder, count in sorted(
                folder_counts.items(), key=lambda x: x[1], reverse=True
            )[:10]:
                print(f"{folder}: {count} arquivos")

            if len(folder_counts) > 10:
                print(f"... e mais {len(folder_counts) - 10} pastas")

        return {
            "file_types": file_types,
            "total_files": len(files),
            "total_size": total_size,
            "folders": folders_found,
        }

    def analyze_drive_structure(self):
        """Análise detalhada da estrutura do Drive"""
        print("\\nANÁLISE INTELIGENTE DO DRIVE")
        print("=" * 50)

        # Buscar arquivos recursivamente
        files = self.get_all_files_recursive()

        if not files:
            print("Nenhum arquivo encontrado para análise.")
            return

        # Análise de padrões
        patterns = {
            "sem_organizacao": 0,
            "duplicados_possiveis": [],
            "arquivos_antigos": 0,
            "arquivos_grandes": 0,
            "sem_extensao": 0,
        }

        file_names = {}
        current_year = datetime.now().year

        for file in files:
            name = file["name"]

            # Detectar possíveis duplicados
            base_name = name.lower()
            if "." in base_name:
                base_name = base_name.rsplit(".", 1)[0]

            if base_name in file_names:
                file_names[base_name].append(file)
            else:
                file_names[base_name] = [file]

            # Arquivos na raiz (sem organização)
            if file.get("folder_path", "/") == "/":
                patterns["sem_organizacao"] += 1

            # Arquivos antigos (mais de 2 anos)
            if "createdTime" in file:
                try:
                    created = datetime.fromisoformat(
                        file["createdTime"].replace("Z", "+00:00")
                    )
                    if created.year < current_year - 2:
                        patterns["arquivos_antigos"] += 1
                except (ValueError, TypeError):
                    pass

            # Arquivos grandes (>50MB)
            if "size" in file and file["size"]:
                try:
                    size_mb = int(file["size"]) / (1024 * 1024)
                    if size_mb > 50:
                        patterns["arquivos_grandes"] += 1
                except (ValueError, TypeError):
                    pass

            # Arquivos sem extensão
            if "." not in name or name.startswith("."):
                patterns["sem_extensao"] += 1

        # Encontrar duplicados
        for base_name, file_list in file_names.items():
            if len(file_list) > 1:
                patterns["duplicados_possiveis"].append(
                    {"name": base_name, "count": len(file_list), "files": file_list}
                )

        # Relatório de análise
        print(" Problemas identificados:")
        print(f"   - {patterns['sem_organizacao']} arquivos na raiz (sem organização)")
        print(f"   - {len(patterns['duplicados_possiveis'])} possíveis duplicados")
        print(f"   - {patterns['arquivos_antigos']} arquivos antigos (>2 anos)")
        print(f"   - {patterns['arquivos_grandes']} arquivos grandes (>50MB)")
        print(f"   - {patterns['sem_extensao']} arquivos sem extensão")

        # Sugestões de organização
        print("\\n SUGESTÕES DE ORGANIZAÇÃO:")
        if patterns["sem_organizacao"] > 10:
            print(f"   - Organizar {patterns['sem_organizacao']} arquivos da raiz")
        if len(patterns["duplicados_possiveis"]) > 0:
            print("   - Revisar possíveis duplicados")
        if patterns["arquivos_antigos"] > 5:
            print("   - Arquivar arquivos antigos")

        return patterns
