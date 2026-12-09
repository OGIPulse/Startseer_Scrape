# ROGII | Help Resources

Source: https://kb.solo.cloud/11.+Calculator+Library

[StarSteer /](/StarSteer) [StarSteer Manual](/StarSteer+Manual)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

11. Calculator Library

This calculator library defines standardized petrophysical formulas that can be used with StarSteer’s [Auto-calculated Logs](https://kb.solo.cloud/2.5+Logs?updated_at=1766511954077), covering geomechanics, mineralogy, porosity, resistivity, temperature, volumetrics and water saturation. Each chart represents a derived log curve computed from input logs (e.g., Rhob, Vp, Vs, Rt, Vsh, Phi) using the equations and naming conventions listed below.

## Geomechanics

| **Calculation** | **Curve Output Name** | **Equation** | **Description** | **Input Parameters** |
| --- | --- | --- | --- | --- |
| Brittleness - from mechanical parameters | BI - Me | BI=Emax​-Emin​E-Emin​​+νmax​-νmin​νmax​-ν​ | Where: 𝐸: Young’s modulus 𝜈: Poisson's ratio | From min and max values of Young's Modulus and Poisson's Ratio Unitless |
| Brittleness - from Mineral | BI - Min | BI=Quartz+Calcite+ClayQuartz\*100 | Mineralogical (common in shale reservoirs) | Mineralogical data is from XRD analyses or XRF recombination of elements. Unitless |
| Brittleness - from XRF | BI-XRF | BI=Si+Ca+Al+FeSi\*100 | Silica (Si or SiO₂) as the brittle component Calcium (Ca or CaO), Aluminum (Al or Al₂O₃), and Iron (Fe or Fe₂O₃) as ductile proxies | Eleental data comes from XRF analyses Unitless |
| Bulk Modulus | K | Rhob \* (Vp^2 - (4/3) \* Vs^2) \* psi conversion | Rhob is density log. Vp is the compressional wave velocity. Vs is the shear wave velocity | Vp and Vs need to come from a dipole sonic analysis typically in psi units |
| Poisson's Ratio | PR | (3 \* K - 2 \* G) / (2 \* (3 \* K + G)) | Lateral strain divided by linear strain. How much a material is lengthened under compressional strain. | K is Bulk Modulus G is Shear Modulus Unitless values |
| Pore Pressure | PP | PP=σv​-(Robs​Rnormal​​)n⋅(σv​-Phydro​) | PP: Pore Pressure; Sv: Overburden Pressure (input log); R\_obs: Observed Resistivity (input log); R\_normal: Normal resistivity trend (baseline, user-defined constant); n: Eaton exponent (typically 1.2 to 1.5 for resistivity); P\_hydro: Hydrostatic pressure. Phydro​=0.433⋅TVD | psi units |
| Shear Modulus | G | Rhob \* Vs^2 \* psi conversion | Rhob is density log. Vs is the shear wave velocity | Vs comes from dipole sonic analysis typically in gigapascal units Gpa or thousand punds per square inch ksi |
| Young's Modulus | E | G \* (3 \* K - G) / (K + G) | Measures stiffness, or how likely a material will stretch or compress. | G is Shear Modulus K is Bulk Modulus typically in gigapascal units GPa |

## Mineralogy

| **Calculation** | **Curve Output Name** | **Equation** | **Description** | **Input Parameters** |
| --- | --- | --- | --- | --- |
| Apparent Matrix value | Rhomaa | (Rhob-(Phind\*Rhofl))/(1-Phind) | Rhomaa - apparent grain density, Rhob - bulk density from log, Phind - neutron-density crossplot porosity, Rhofl - density of fluid | Phind is also Phix calculation g/cc units |
| CEC | CEC | a constant based upon clay species | Cation Exchange Coefficient in clay-space from core analyses |  |

## Porosity

| **Calculation** | **Curve Output Name** | **Equation** | **Description** | **Input Parameters** |
| --- | --- | --- | --- | --- |
| Cross plot porosity | Phix | (Nphi + Dphi) / 2 | Average porosity from Density and Neutron porosity logs | Nphi and Dphi come from wireline or LWD logs v/v (volume/volume) or pu (porosity unit) units and decimal values |
| Effective porosity | Phie | Phi \* Vsh | Effective porosity - used in further calculations. Porosity \* Shale Volume Porosity from Dphi or Phix Vsh is from user specified Vsh curve | User selects Phix or Dphi as the input based upon correlations to rock data. User also selects correct Vsh methodology from correlations to rock data. v/v (volume/volume) units or pu (porosity unit) units. Decimal values. Typically scaled 0.2 - 0 |
| Sonic Porosity - Rhymer Hunt | Sphirh | ((Dtlog - Dtma)/Dtlog) \* (1/Cp) | Cp = (Dtsh \* C)/100 C ranges from .8 - 1.2 More commonly used in areas with slow Shale travel times such as Gulf Coast region From Dresser Atlas Well Logging and Interpretation Techniques (1982) Dtlog = log values of travel time Dtma - matrix travel time Dtfl - fluid travel time Values can be found in wireline chartbooks | v/v (volume/volume) or pu (porosity unit) units and decimal values |
| Sonic Porosity - Wylie | Sphiw | (Dtlog - Dtma) / (Dtfl - Dtma) | Dtlog = log values of travel time Dtma - matrix travel time Dtfl - fluid travel time Values can be found in wireline chartbooks | v/v (volume/volume) or pu (porosity unit) units and decimal values |

## Reservoir Characterization

| **Calculation** | **Curve Output Name** | **Equation** | **Description** | **Input Parameters** |
| --- | --- | --- | --- | --- |
| TOC | TOC | (154.497/Rhob) - 57.261 | Rhob - density log TOC is in wt% From this article <https://www.searchanddiscovery.com/documents/2013/41162charsky/ndx_charsky.pdf> | wt% units |
| Bulk Volume Hydrocarbon | Bvh | Phie \* (1-Sw) | bulk volume of hydrocarbons in the rock. Sw is from user specified methodology (Archie, Simondeaux, etc) | Phie is calculated above |
| Bulk Volume Water | Bvw | Phie \* Sw | bulk volume of water in the rocks. Sw is from user specified methodology (Archie, Simondeaux, etc.) | Phie is calculated above |
| Gas in place | GIP | (43560 \* A \* h \* Phie \* (1-Sw)) / Bg | r = recovery factor h = thickness A = well spacing in acres Bg = volume factor of gas | Bg is from reservoir fluid analyses |
| Oil in place | OIP | (7758 \* r \* Phie \* (1-Sw) \* h \*A) / Bo | r = recovery factor h = thickness A = well spacing in acres Bo = volume factor of oil | Bo is from reservoir fluid analyses |
| Permeability - Morris Biggs | kmb | ((C\*Phi^3)/Swi)^2 | C = 250 for oil 80 for gas Phi and Sw are dec values | Phi can be Dphi, Phix, Phie based upon correlation to core values units typically in milliDarcy mD |
| Permeability - Timur | ktimur | 0.136 \* (Phi^4.4)/(Swi^2) | Swi - irreducible water saturation Phi - effective porosity | Swi comes from core analysis unitys typically in milliDarcy mD |
| Ratio Method | Sw/Sxo | ((Rxo/Rt)/(Rmf/Rw))^1/2 | moveable hydrocarbon index (Sw/Sxo) without knowing porosity. (Archie without porosity tools) | Sw is the same as Sxo in 100%wet and impermeable zones. Scale is 0-1. Rw is a known value or calculated from other logs. Rmf is from the log header. Rxo is the shallowest resistivity reading. Rt is the deepest resistivity reading. |
| U | U | Rhob \* Pe | Bulk density multiplied by Photoelectric curve to help show variability | Data comes from wireline or LWD tools. barn/cm^3 (barn per cubic centimeter) is the unit |

## Resistivity

| **Calculation** | **Curve Output Name** | **Equation** | **Description** | **Input Parameters** |
| --- | --- | --- | --- | --- |
| Arp's | R2 | (R1(T1+6.77))/(T2 + 6.77) | How Resistivity changes with temperature. R1 and T1 are known values. R2 and T2 are the resistivity and temperature at a different depth. 6.77 is the constant for Farenheit conversions https://www.kgs.ku.edu/PRS/Info/pdf/doveton3.PDF | Celsius conversion is 23.77 |
| Resistivity of the mud filtrate (Rmf) at Formation Temp | RmfTf | (Rmfsurf\*(Tsurf+6.77))/(Tf+6.77) | Convert surface measured temp (Rmf) to formation temperature. Rmfsurf - Rmf at measured temp, Tsurf - measured temp of Rmf | Rmf is from log header. Tsurf is also from log header. Tf is calculated. |

## Temperature

| **Calculation** | **Curve Output Name** | **Equation** | **Description** | **Input Parameters** |
| --- | --- | --- | --- | --- |
| Formation Temp | Tf | (((BHT - AMST)/TD)\* MD) + AMST | Calculate formation temperature at depth. BHT - Bottom Hole Temperature (from log header) AMST - Average Mean Surface Temperature TD - Total Depth (from log header) MD - Measured Depth | 6.77 is the constant for Farenheit conversions, Celsius conversion is 23.77 |

## Volumetrics/Reservoir Characterization

| **Calculation** | **Curve Output Name** | **Equation** | **Description** | **Input Parameters** |
| --- | --- | --- | --- | --- |
| Specific gas gravity | SG | (P \* (Sum(C1:C8+ )/100)) / ( .0821 \* T) | Calculated from mudlog gas, isotube, or isojar data P is in atmospheres T is in Kelvins C1 to C8+ is from gas chromatography and in g/mol | Unitless |

## Vshale

| **Calculation** | **Curve Output Name** | **Equation** | **Description** | **Input Parameters** |
| --- | --- | --- | --- | --- |
| Clavier | Vshcl | 1.7 - sqrt(3.38 - (Vshi + 0.7)^2) | Clavier correation of Vsh index to core Vshi = Vshale already in ROGII | decimal values scaled from 0 - 1 |
| Larianov - old | Vshlo | 0.33 \* (2^(2 \* Vshi)-1) | Larianov correlation of Vsh index to old (stratigraphically) core Vshi = Vshale already in ROGII | decimal values scaled from 0 - 1 |
| Larianov - tertiary | Vshlt | 0.083 \* (2^(3.7 \* Vshi)-1) | Larianov correlation of Vsh index to tetiary (stratigraphically) core Vshi = Vshale already in ROGII | decimal values scaled from 0 - 1 |
| SP | Vshsp | (SP - SPcl) / (SPsh - SPcl) | SP = log SPcl - clean point SPsh - shale point | decimal values scaled from 0 - 1 |
| Steiber | Vshst | Vshi / (3 - (2 \* Vshi)) | Steiber correlation of Vsh index to core Vshi = Vshale already in ROGII | decimal values scaled from 0 - 1 |

## Water Saturation

| **Calculation** | **Curve Output Name** | **Equation** | **Description** | **Input Parameters** |
| --- | --- | --- | --- | --- |
| Apparent Water Resisitivity | Rwa | Rt \* DPhi^2 | Apparent water resistivity. In a 100% wet formation this can be used for Rw in Sw equations. This is also a quick look for hydrocarbons. | Rt and Dphi are from wireline or LWD data ohmm units |
| Dual Water | Swdw | Ct = Cw \* [1 - ((W\*Qv) / Swtotal)] \* Phitotal^m \* Swtotal^n + B \* Qv \* Phitotal^m \* Swtotal^(n-1) | In conductivity space W is from fractional pore space B and Qv are from lab measurements on clay minerals Qv = CEC \* rg \* (1-phi)/(100\*phi) Similar to Waxman-Smits Do not recommend using at this time due to iterative nature of this equation |  |
| Indonesia | SWindonesia | (sqrt(1/Rt)/(Vsh^(1-0.5\*Vsh)/sqrt(Rsh))+sqrt(Phie^m)/(a\*Rw))^(2/n) | Shaly sand water saturation (works for fresh formation water) | Rt is the deepest resistivity reading. Vsh is user selected Vsh method as correlated to core data. Rsh is the deepest resistivity reading in shale zone. Phie is effective porosity calculated above. Rw, a, m, n are constants. Decimal values scaled 0-1. |
| Modified Simandoux | Swmodsim | ((a\*Rw)/(2\*Phie^m))\*(sqrt(Vsh/Rsh)^2+((4\*Phie^m)/(a\*Rw\*Rt))-(Vsh/Rsh))^(n/2) | In shale space | Rt is the deepest resistivity reading. Vsh is user selected Vsh method as correlated to core data. Rsh is the deepest resistivity reading in shale zone. Phie is effective porosity calculated above. Rw, a, m, n are constants. Decimal values scaled 0-1 |
| Moveable Water | Swmov | Sw - Swirr | Moveable water in the rock Swirr from core analyses | Sw is from user selection and Swirr is from core analyses of irreducible water saturation. |
| Simandoux | Swsim | ((a\*Rw)/(2\*Phie^m))\*(sqrt(Vsh/Rsh)^2+((4\*Phie^m)/(a\*Rw\*Rt))-(Vsh/Rsh)) | Shaly sand water saturation | Rt is the deepest resistivity reading. Vsh is user selected Vsh method as correlated to core data. Rsh is the deepest resistivity reading in shale zone. Phie is effective porosity calculated above. Rw, a, m, n are constants. Decimal values scaled 0-1 |
| Water saturation in the flushed zone | Sxo | Sxo = ((a\*Rmf)/(Rxo\*Phi)^m)^(1/n) | Rmf - Mud filterate, Rxo - flushed zone resistivity | Rmf is from the log header. Rxo is from the shallowest resistivity reading. A,m,n are constants. |
| Waxman Smits | Swws | Rw / (Rt \* Phie^m \* (1 + Rw \* B (Qv/Sw))) | Iterative process B and Qv are from lab measurements on Clay minerals Qv = CEC \* rg \* (1-phi)/(100\*phi) https://www.jmest.org/wp-content/uploads/JMESTN42351620.pdf Do not recommend using at this time due to the iterative nature of this equation |  |