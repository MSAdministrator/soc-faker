# soc-faker

soc-faker is used to generate fake data for use by Security Operation Centers, Information security professionals, product teams, and many more.

## Getting Started

`soc-faker` works with Python 3.6 or greater. You can install `soc-faker` using `pip` as well as cloning this repository directly.

At the time of writing this document, `soc-faker` has the ability to fake data for the following main categories.  You can find specific details for each category by selecting the links below:

* [Agent](docs/source/faker/agent.md)
* [Alert](docs/source/faker/alert.md)
* [Application](docs/source/faker/application.md)
* [Cloud](docs/source/faker/cloud.md)
* [Computer](docs/source/faker/computer.md)
* [Container](docs/source/faker/container.md)
* [DNS](docs/source/faker/dns.md)
* [Email](docs/source/faker/email.md)
* [Employee](docs/source/faker/employee.md)
* [File](docs/source/faker/file.md)
* [HTTP](docs/source/faker/http.md)
* [Location](docs/source/faker/location.md)
* [Logs](docs/source/faker/logs.md)
    * [SysMon](docs/source/faker/sysmon.md)
    * [Windows Event Logs](docs/source/faker/eventlog.md)
* [Network](docs/source/faker/network.md)
* [Operating System](docs/source/faker/operating_system.md)
* [Organization](docs/source/faker/organization.md)
* [PCAP](docs/source/faker/pcap.md)
* [Process](docs/source/faker/process.md)
* Products
    * [AlienVault USM](docs/source/faker/alienvaultusm.md)
    * [Azure](docs/source/faker/azure.md)
    * [Elastic](docs/source/faker/elastic.md)
    * [QualysGuard](docs/source/faker/qualysguard.md)
    * [ServiceNow](docs/source/faker/servicenow.md)
* [Registry](docs/source/faker/registry.md)
* [Timestamp](docs/source/faker/timestamp.md)
* [Url](docs/source/faker/url.md)
* [User Agent](docs/source/faker/useragent.md)
* [Vulnerability](docs/source/faker/vulnerability)
* [Words](docs/source/faker/words.md)


### Installing soc-faker

```bash
pip install soc-faker --user
```

### Installing from source

soc-faker uses [uv](https://docs.astral.sh/uv/) for dependency management:

```bash
git clone https://github.com/MSAdministrator/soc-faker.git
cd soc-faker
uv sync
```

Run anything in the project environment with `uv run`, e.g. `uv run soc-faker`.

### Prerequisites

- Python 3.11 or later
- [uv](https://docs.astral.sh/uv/) for development

Runtime dependencies (`requests`, `pendulum`, `beautifulsoup4`, `lxml`,
`html5lib`, `xmltodict`, `netaddr`, `fire`, `lorem-text`) are declared in
`pyproject.toml` and locked in `uv.lock`.

## Usage

`soc-faker` is a Python package that can be imported or be used via the command line utility to generate fake data related to security tools, products, and general data related to security.

### Importing soc-faker

After you have installed `soc-faker` from source or using `pip` you can import and instantiate it by doing the following:

```python
from socfaker import SocFaker

sc = SocFaker()
```

Once you have instantiated an instance of `soc-faker` you can then access any of the [different properties and methods](docs/source/index.md) avaialble based on your needs. If you would like to see soc-faker in action, then please see the [bin/test.py](bin/test.py) script in the repository under the `bin` folder for an example of all avaialble properties and methods.

Additionally, please read the [documentation](docs/source/index.md) for more details about each avaialble property and method.

### Command-Line Usage

When `soc-faker` is installed, it automatically creates a command-line utility for your use.  This utility can be accessed by simply typing `soc-faker` in your shell of choice.

To see `soc-faker` help type:

```bash
soc-faker
# or
soc-faker --help
```

You can access each property just like you can from the library, the only difference is you replace a `.` between properties with a space.  For example, if you wanted to get some randomly generated `hashes` quickly you can run:

```bash
soc-faker file hashes
```

This will return the following to your shell:


```output
md5:    aa3150ac34ee6a5911e61ab6a5052a6d
sha1:   de5c15f64d979ed84bac340c334a63d94401059d
sha256: 118a9f9de8f3dd6471ef113959485ecbaf66368dea16758eab4e22da182d0e9f
```

If you run into any issues, just type what you think is correct and the built-in help will guide you through all available groups, commands, etc. for each data point within `soc-faker`.

### Development

Common tasks are in the `Makefile`:

```bash
uv sync                 # install the environment
uv run pre-commit install
make check              # lockfile, pre-commit (ruff + hygiene), mypy
make test               # run the test suite
make coverage           # tests with coverage
```

The project is linted and formatted with [ruff](https://docs.astral.sh/ruff/),
type-checked with [mypy](https://mypy-lang.org/) (strict), and tested with
pytest. CI runs all three across Python 3.11-3.13 on Linux, macOS and Windows.

## Running the tests

```bash
make test
# or
uv run pytest
```

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct, and the process for submitting pull requests to us.

## Versioning

We use [SemVer](http://semver.org/) for versioning.

## Change Log

Please read [CHANGELOG.md](CHANGELOG.md) for details on features for a specific version of `soc-faker`

## Authors

* Josh Rickard - *Initial work* - [MSAdministrator](https://github.com/msadministrator)
* Nick Tausek

See also the list of [contributors](https://github.com/{github_username}/{package_name}/contributors) who participated in this project.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE.md) file for details

## Credits

`soc-faker` is a [Swimlane](https://swimlane.com) open-source project; we believe in giving back to the open-source community by sharing some of the projects we build for our application. Swimlane is an automated cyber security operations and incident response platform that enables cyber security teams to leverage threat intelligence, speed up incident response and automate security operations.

[SecOps Hub](https://secopshub.com) is an open, product-agnostic, online community for security professionals to share ideas, use cases, best practices, and incident response strategies.

## Acknowledgments

* This project utilizes data from the OSSEM project by [hunters-forge](https://github.com/hunters-forge/OSSEM)
