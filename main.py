#!/usr/bin/env python3
"""
Organizador Inteligente de Google Drive com Claude Code

Sistema que permite ao Claude Code analisar e organizar arquivos do Google Drive
de forma personalizada para cada usuário:

- Análise inteligente do conteúdo dos arquivos
- Criação de estruturas organizacionais personalizadas para cada usuário
- Categorização automática baseada no contexto individual
- Organização hierárquica otimizada e única
- Preservação total dos arquivos (apenas move, nunca deleta)

Uso: Execute este script e peça ao Claude Code para organizar seu Drive
Exemplo: "Claude, analise e organize meu Google Drive de forma inteligente"
"""

import sys
import os
from datetime import datetime
from typing import Any

# Adicionar o diretório src ao path
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from src.google_drive_auth import GoogleDriveAuth
from src.file_organizer import GoogleDriveOrganizer


class ClaudeCodeOrganizer:
    """
    Organizador especialmente projetado para funcionar com Claude Code
    Permite que o Claude Code acesse e organize arquivos do Google Drive
    """

    def __init__(self):
        self.auth = None
        self.service = None
        self.organizer = None
        self.setup_complete = False

    def setup(self):
        """Configura a autenticação e serviços"""
        try:
            print("Configurando autenticação com Google Drive...")
            self.auth = GoogleDriveAuth()
            self.service = self.auth.authenticate()
            self.organizer = GoogleDriveOrganizer(self.service)
            self.setup_complete = True
            print("Configuração concluída com sucesso!")
            return True
        except Exception as e:
            print(f"Erro na configuração: {e}")
            return False

    def get_file_analysis_data(self, recursive: bool = True) -> dict[str, Any]:
        """
        Obtém dados dos arquivos para análise pelo Claude Code
        Retorna estrutura de dados que o Claude pode analisar
        """
        if not self.setup_complete:
            return {"error": "Setup não realizado"}

        print("Coletando dados dos arquivos para análise...")

        # Buscar arquivos
        if recursive:
            files = self.organizer.get_all_files_recursive()
        else:
            files = self.organizer.get_all_files(include_folders=False)

        if not files:
            return {"error": "Nenhum arquivo encontrado"}

        analysis_data = {
            "total_files": len(files),
            "scan_type": "recursive" if recursive else "root_only",
            "timestamp": datetime.now().isoformat(),
            "files": [],
        }

        for file_info in files:
            # Preparar dados do arquivo para análise
            file_data = {
                "id": file_info.get("id"),
                "name": file_info.get("name", ""),
                "mime_type": file_info.get("mimeType", ""),
                "size": file_info.get("size", 0),
                "created_time": file_info.get("createdTime", ""),
                "modified_time": file_info.get("modifiedTime", ""),
                "folder_path": file_info.get("folder_path", "/"),
                "parents": file_info.get("parents", []),
                # Dados para análise
                "extension": self._get_file_extension(file_info.get("name", "")),
                "size_category": self._categorize_file_size(file_info.get("size", 0)),
                "age_category": self._categorize_file_age(
                    file_info.get("createdTime", "")
                ),
                "name_keywords": self._extract_keywords_from_name(
                    file_info.get("name", "")
                ),
                "is_google_workspace": "google-apps" in file_info.get("mimeType", ""),
                "current_organization_level": self._assess_current_organization(
                    file_info.get("folder_path", "/")
                ),
            }

            analysis_data["files"].append(file_data)

        # Estatísticas gerais
        analysis_data["statistics"] = self._generate_statistics(analysis_data["files"])

        return analysis_data

    def _get_file_extension(self, filename: str) -> str:
        """Extrai extensão do arquivo"""
        if "." in filename and not filename.startswith("."):
            return filename.split(".")[-1].lower()
        return ""

    def _categorize_file_size(self, size: Any) -> str:
        """Categoriza arquivo por tamanho"""
        if not size or not str(size).isdigit():
            return "unknown"

        size_bytes = int(size)
        if size_bytes < 1024 * 1024:  # < 1MB
            return "small"
        elif size_bytes < 50 * 1024 * 1024:  # < 50MB
            return "medium"
        else:
            return "large"

    def _categorize_file_age(self, created_time: str) -> str:
        """Categoriza arquivo por idade"""
        if not created_time:
            return "unknown"

        try:
            created = datetime.fromisoformat(created_time.replace("Z", "+00:00"))
            now = datetime.now(created.tzinfo)
            days_old = (now - created).days

            if days_old < 30:
                return "recent"
            elif days_old < 365:
                return "current_year"
            elif days_old < 365 * 2:
                return "last_year"
            else:
                return "old"
        except (ValueError, TypeError):
            return "unknown"

    def _extract_keywords_from_name(self, filename: str) -> list[str]:
        """Extrai palavras-chave do nome do arquivo"""
        import re

        # Remove extensão
        if "." in filename:
            name_without_ext = filename.rsplit(".", 1)[0]
        else:
            name_without_ext = filename

        # Extrai palavras (remove números simples e caracteres especiais)
        words = re.findall(
            r"\b[a-záàâãéêíóôõúçA-ZÁÀÂÃÉÊÍÓÔÕÚÇ]{3,}\b", name_without_ext.lower()
        )

        return words[:10]  # Máximo 10 palavras-chave

    def _assess_current_organization(self, folder_path: str) -> str:
        """Avalia nível atual de organização"""
        if folder_path == "/":
            return "root_unorganized"

        path_parts = folder_path.strip("/").split("/")
        depth = len(path_parts)

        if depth == 1:
            return "basic_organization"
        elif depth >= 2:
            return "well_organized"
        else:
            return "unorganized"

    def _generate_statistics(self, files: list[dict]) -> dict[str, Any]:
        """Gera estatísticas dos arquivos"""
        stats = {
            "mime_types": {},
            "extensions": {},
            "size_distribution": {"small": 0, "medium": 0, "large": 0, "unknown": 0},
            "age_distribution": {
                "recent": 0,
                "current_year": 0,
                "last_year": 0,
                "old": 0,
                "unknown": 0,
            },
            "organization_levels": {
                "root_unorganized": 0,
                "basic_organization": 0,
                "well_organized": 0,
                "unorganized": 0,
            },
            "total_size_mb": 0,
            "google_workspace_files": 0,
        }

        total_size = 0

        for file_data in files:
            # MIME types
            mime_type = file_data.get("mime_type", "unknown")
            stats["mime_types"][mime_type] = stats["mime_types"].get(mime_type, 0) + 1

            # Extensions
            extension = file_data.get("extension", "none")
            stats["extensions"][extension] = stats["extensions"].get(extension, 0) + 1

            # Size distribution
            size_cat = file_data.get("size_category", "unknown")
            stats["size_distribution"][size_cat] += 1

            # Age distribution
            age_cat = file_data.get("age_category", "unknown")
            stats["age_distribution"][age_cat] += 1

            # Organization levels
            org_level = file_data.get("current_organization_level", "unorganized")
            stats["organization_levels"][org_level] += 1

            # Total size
            if file_data.get("size") and str(file_data["size"]).isdigit():
                total_size += int(file_data["size"])

            # Google Workspace
            if file_data.get("is_google_workspace"):
                stats["google_workspace_files"] += 1

        stats["total_size_mb"] = round(total_size / (1024 * 1024), 2)

        return stats

    def execute_organization_plan(
        self, organization_plan: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Executa um plano de organização criado pelo Claude Code

        Args:
            organization_plan: Dicionário com o plano de organização
                {
                    "files": [
                        {
                            "file_id": "id_do_arquivo",
                            "current_path": "caminho_atual",
                            "target_path": ["nova", "estrutura", "de", "pastas"],
                            "reasoning": "motivo da mudança"
                        }
                    ],
                    "folders_to_create": [
                        {
                            "path": ["caminho", "da", "pasta"],
                            "description": "descrição da pasta"
                        }
                    ]
                }
        """
        if not self.setup_complete:
            return {"error": "Setup não realizado"}

        print("Executando plano de organização...")

        results = {
            "success": True,
            "folders_created": 0,
            "files_moved": 0,
            "errors": [],
            "summary": {},
        }

        try:
            # Criar pastas necessárias
            folder_ids = {}
            base_folder_id = self.organizer.create_folder("Drive_Organizado_Claude")

            if not base_folder_id:
                return {"error": "Falha ao criar pasta base"}

            folder_ids["root"] = base_folder_id

            # Criar estrutura de pastas
            for folder_info in organization_plan.get("folders_to_create", []):
                folder_path = folder_info["path"]
                folder_id = self.organizer.create_folder_hierarchy(
                    folder_path, base_folder_id
                )

                if folder_id:
                    folder_ids["/".join(folder_path)] = folder_id
                    results["folders_created"] += 1
                    print(f"Pasta criada: {'/'.join(folder_path)}")
                else:
                    error_msg = f"Falha ao criar pasta: {'/'.join(folder_path)}"
                    results["errors"].append(error_msg)
                    print(f"Erro: {error_msg}")

            # Mover arquivos
            for file_plan in organization_plan.get("files", []):
                try:
                    file_id = file_plan["file_id"]
                    target_path = "/".join(file_plan["target_path"])

                    # Encontrar ID da pasta de destino
                    target_folder_id = folder_ids.get(target_path)

                    if not target_folder_id:
                        # Criar pasta se não existe
                        target_folder_id = self.organizer.create_folder_hierarchy(
                            file_plan["target_path"], base_folder_id
                        )
                        if target_folder_id:
                            folder_ids[target_path] = target_folder_id

                    if target_folder_id:
                        # Obter pais atuais do arquivo
                        file_info = (
                            self.service.files()
                            .get(fileId=file_id, fields="parents,name")
                            .execute()
                        )
                        current_parents = file_info.get("parents", [])

                        if current_parents:
                            success = self.organizer.move_file(
                                file_id, target_folder_id, current_parents[0]
                            )

                            if success:
                                results["files_moved"] += 1
                                print(f"Movido: {file_info['name']} -> {target_path}")
                            else:
                                error_msg = (
                                    f"Falha ao mover: {file_info.get('name', file_id)}"
                                )
                                results["errors"].append(error_msg)
                                print(f"Erro: {error_msg}")
                    else:
                        error_msg = f"Pasta de destino não encontrada: {target_path}"
                        results["errors"].append(error_msg)
                        print(f"Erro: {error_msg}")

                except Exception as e:
                    error_msg = f"Erro ao processar arquivo {file_plan.get('file_id', 'unknown')}: {str(e)}"
                    results["errors"].append(error_msg)
                    print(f"Erro: {error_msg}")

            # Gerar resumo
            results["summary"] = {
                "total_folders_planned": len(
                    organization_plan.get("folders_to_create", [])
                ),
                "total_files_planned": len(organization_plan.get("files", [])),
                "success_rate_folders": results["folders_created"]
                / max(len(organization_plan.get("folders_to_create", [])), 1),
                "success_rate_files": results["files_moved"]
                / max(len(organization_plan.get("files", [])), 1),
                "has_errors": len(results["errors"]) > 0,
            }

            print("\nOrganização concluída!")
            print(f"Pastas criadas: {results['folders_created']}")
            print(f"Arquivos movidos: {results['files_moved']}")
            print(f"Erros: {len(results['errors'])}")

            return results

        except Exception as e:
            results["success"] = False
            results["errors"].append(f"Erro geral: {str(e)}")
            return results


# Funções utilitárias para uso direto pelo Claude Code


def get_drive_analysis(recursive: bool = True) -> dict[str, Any]:
    """
    Função para o Claude Code obter análise completa do Drive
    """
    organizer = ClaudeCodeOrganizer()

    if not organizer.setup():
        return {"error": "Falha na configuração"}

    return organizer.get_file_analysis_data(recursive=recursive)


def execute_organization(plan: dict[str, Any]) -> dict[str, Any]:
    """
    Função para o Claude Code executar um plano de organização
    """
    organizer = ClaudeCodeOrganizer()

    if not organizer.setup():
        return {"error": "Falha na configuração"}

    return organizer.execute_organization_plan(plan)


if __name__ == "__main__":
    print("=== ORGANIZADOR INTELIGENTE DE GOOGLE DRIVE ===")
    print("\nSistema de Organização Personalizada com Claude Code")
    print("\nComo usar:")
    print("1. Execute este script: python main.py")
    print("2. No Claude Code, peça: 'Claude, analise e organize meu Google Drive'")
    print("\nO Claude Code irá:")
    print("   - Analisar TODO o conteúdo dos seus arquivos")
    print("   - Identificar padrões únicos do seu trabalho/vida")
    print("   - Criar uma estrutura organizacional PERSONALIZADA")
    print("   - Organizar tudo de forma inteligente e contextual")

    # Teste de conectividade
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        print("\nTestando conexão com Google Drive...")
        organizer = ClaudeCodeOrganizer()
        if organizer.setup():
            data = organizer.get_file_analysis_data(recursive=False)
            total_files = data.get("total_files", 0)
            print(f"Conexão OK! Encontrados {total_files} arquivos na raiz.")
            print("Pronto para análise inteligente com Claude Code!")
        else:
            print("Erro na conexão. Verifique credentials.json")
    else:
        print("\nScript rodando! Agora você pode usar o Claude Code.")
        print("\nExemplos de comandos:")
        print("   'Claude, analise e organize meu Google Drive'")
        print("   'Claude, crie uma estrutura organizacional personalizada'")
        print("   'Claude, organize meus arquivos por contexto e projeto'")
        print("\nPara testar conexão: python main.py test")

        # Manter o script rodando para o Claude Code usar
        try:
            input(
                "\nPressione ENTER para sair (deixe rodando para usar com Claude Code)..."
            )
        except KeyboardInterrupt:
            print("\nSaindo...")
