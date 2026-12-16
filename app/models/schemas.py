from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Literal, Optional
from datetime import date, datetime
from typing import Dict, Any

app = FastAPI()

class FolioRequest(BaseModel):
    CaseNumber : str

class FolioResponse(BaseModel):
    Case_List: Dict[str, Any]

class AutoData(BaseModel):
    cp: str
    modelo: str
    marca: str
    version: str
    fecha_nacimiento_conductor: date
    genero: str

class GMMData(BaseModel):
    negocio: str
    genero: str
    edad: int

class HogarData(BaseModel):
    tipo_de_vivienda: str
    propietario: bool
    cp: str

class VidaTotalData(BaseModel):
    genero: str
    edad: int
    fumador: bool

class VidaMasData(BaseModel):
    fecha_nacimiento: date
    genero: str
    fumador: bool

class PlanSeguroData(BaseModel):
    genero: str
    fecha_nacimiento: date
    estado: str

class MascotaData(BaseModel):
    raza: str
    edad_mascota: int
    tipo_mascota: str
    genero_mascota: str
    cp_contrante: str
    edad_contratante: int

class ViajesData(BaseModel):
    fecha_inicio: date
    fecha_fin: date
    pais_region: str
    no_asegurados: int
    mayores_de_edad: bool

class CreateCotizacionRequest(BaseModel):
    nombre: str
    expediente_colaborador: Optional[str] = None
    origen_prospecto: Optional[str] = None
    telefono: str
    auto_data: Optional[AutoData] = None
    gmm_data: Optional[GMMData] = None
    hogar_data: Optional[HogarData] = None
    vida_total_data: Optional[VidaTotalData] = None
    vida_mas_data: Optional[VidaMasData] = None
    plan_seguro_data: Optional[PlanSeguroData] = None
    mascota_data: Optional[MascotaData] = None
    viajes_data: Optional[ViajesData] = None

class RegistroCampaignRequest(BaseModel):
    expediente: Optional[str] = None
    telefono: Optional[str] = None
    correo: Optional[str] = None
    negocio: Optional[str] = None
    primer_nombre: Optional[str] = None
    segundo_nombre: Optional[str] = None
    apellidos: Optional[str] = None
    ocupacion: Optional[str] = None
    numero_asesor: Optional[str] = None

class RegistroCampaignResponse(BaseModel):
    account_id: Optional[str] = None
    contact_id: Optional[str] = None
    lead_id: Optional[str] = None
    campaign_member_id: str
    negocio: str
class CreateLeadCampoRequest(BaseModel):
    nombre: str
    apellido_paterno: str
    apellido_materno: Optional[str] = None
    fecha_nacimiento: date
    genero: str
    email: str
    telefono: str
    empresa: Optional[str] = None
    expediente_colaborador: Optional[str] = None
    company: Optional[str] = None
    seguros: List[str]
    numero_asesor: str

class CreateLeadCampoResponse(BaseModel):
    lead_id: str
    nombre_completo: str
    asesor_asignado: str
    asesor_telefono: Optional[str] = None
    asesor_correo: Optional[str] = None

class AsesorExternoResponse(BaseModel):
    Name: Optional[str] = None
    Numero_de_asesor__c: Optional[str] = None
    Puesto__c: Optional[str] = None
    Zona__c: Optional[str] = None
    Correo_electronico__c: Optional[str] = None
    Numero_telefonico__c: Optional[str] = None

class CreateCotizacionResponse(BaseModel):
    asesor: str

class DatosContactoRequest(BaseModel):
    expediente_colaborador: str

class DatosContactoResponse(BaseModel):
    expediente_buscado: str
    nombre_cuenta: Optional[str] = None
    correo: Optional[str] = None
    telefono: Optional[str] = None
    mensaje: str

class CrearFolioRequest(BaseModel):
    expediente_colaborador: str
    tipo_movimiento: Literal['Duplicado', 'Facturas']
    numero_poliza: Optional[str] = None
    ramo: Optional[str] = None
    correo: Optional[str] = None
    telefono: Optional[str] = None
    origen_folio: Optional[str] = None

class CrearFolioResponse(BaseModel):
    case_id: str
    case_number: Optional[str] = None
    case_link: Optional[str] = None
    mensaje: str

class FolioCuentaItem(BaseModel):
    CaseNumber: Optional[str] = None
    Estado: Optional[str] = None
    Tipo_movimiento: Optional[str] = None
    Tipo: Optional[str] = None
    Fecha_creacion: Optional[datetime] = None

class FoliosPorExpedienteResponse(BaseModel):
    expediente_buscado: str
    empresa: str
    account_id: str
    nombre_cuenta: Optional[str] = None
    folios: List[FolioCuentaItem]

