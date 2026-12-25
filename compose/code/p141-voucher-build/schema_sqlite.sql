PRAGMA foreign_keys=ON;

CREATE TABLE `person_per` (
  `per_ID` INTEGER NOT NULL,
  `per_Title` VARCHAR(50) default NULL,
  `per_FirstName` VARCHAR(50) default NULL,
  `per_MiddleName` VARCHAR(50) default NULL,
  `per_LastName` VARCHAR(50) default NULL,
  `per_Suffix` VARCHAR(50) default NULL,
  `per_Address1` VARCHAR(50) default NULL,
  `per_Address2` VARCHAR(50) default NULL,
  `per_City` VARCHAR(50) default NULL,
  `per_State` VARCHAR(50) default NULL,
  `per_Zip` VARCHAR(50) default NULL,
  `per_Country` VARCHAR(50) default NULL,
  `per_HomePhone` VARCHAR(30) default NULL,
  `per_WorkPhone` VARCHAR(30) default NULL,
  `per_CellPhone` VARCHAR(30) default NULL,
  `per_Email` VARCHAR(100) default NULL,
  `per_WorkEmail` VARCHAR(50) default NULL,
  `per_BirthMonth` INTEGER NOT NULL default '0',
  `per_BirthDay` INTEGER NOT NULL default '0',
  `per_BirthYear` INTEGER default NULL,
  `per_MembershipDate` TEXT default NULL,
  `per_DateDeceased` TEXT default NULL,
  `per_Gender` INTEGER NOT NULL default '0',
  `per_fmr_ID` INTEGER NOT NULL default '0',
  `per_cls_ID` INTEGER NOT NULL default '0',
  `per_fam_ID` INTEGER DEFAULT NULL,
  `per_Envelope` INTEGER default NULL,
  `per_DateLastEdited` TEXT default NULL,
  `per_DateEntered` TEXT NOT NULL,
  `per_EnteredBy` INTEGER  NOT NULL default '0',
  `per_EditedBy` INTEGER default '0',
  `per_FriendDate` TEXT default NULL,
  `per_Flags` INTEGER NOT NULL default '0',
  `per_Facebook` VARCHAR(50) default NULL,
  `per_Twitter` VARCHAR(50) default NULL,
  `per_LinkedIn` VARCHAR(50) default NULL,
  `per_DateDeactivated` TEXT DEFAULT NULL,
  `per_NeedsReview` INTEGER NOT NULL default '0',
  `per_grd_ID` INTEGER default NULL,
  `per_Latitude` double default NULL,
  `per_Longitude` double default NULL,
  `per_GeocodeTriedAt` timestamp NULL default NULL,
  `per_ExternalID` VARCHAR(50) default NULL,
  `per_Guid` char(36) DEFAULT NULL,
  `import_batch_id` INTEGER DEFAULT NULL,
  `per_DirectoryOptOut` INTEGER NOT NULL default '0',
  `per_DirectoryHideAddress` INTEGER NOT NULL default '0',
  `per_DirectoryHideHomePhone` INTEGER NOT NULL default '0',
  `per_DirectoryHideCellPhone` INTEGER NOT NULL default '0',
  `per_DirectoryHideWorkPhone` INTEGER NOT NULL default '0',
  `per_DirectoryHideEmail` INTEGER NOT NULL default '0',
  `per_DirectoryHideWorkEmail` INTEGER NOT NULL default '0',
  `per_DirectoryHideBirthday` INTEGER NOT NULL default '0',
  `per_DirectoryHideWedding` INTEGER NOT NULL default '0',
  PRIMARY KEY  (`per_ID`)
);

CREATE TABLE `person_custom` (
  `per_ID` INTEGER NOT NULL,
  PRIMARY KEY  (`per_ID`)
);

CREATE TABLE `person_custom_master` (
  `custom_Order` INTEGER NOT NULL default '0',
  `custom_Field` VARCHAR(5) NOT NULL default '',
  `custom_Name` VARCHAR(40) NOT NULL default '',
  `custom_Special` INTEGER default NULL,
  `custom_FieldSec` INTEGER NOT NULL,
  `type_ID` INTEGER NOT NULL default '0',
  PRIMARY KEY (`custom_Field`)
);

CREATE TABLE `events_event` (
  `event_id` INTEGER NOT NULL,
  `event_type` INT DEFAULT NULL,
  `event_title` VARCHAR(255) NOT NULL default '',
  `event_desc` VARCHAR(255) default NULL,
  `event_text` text,
  `event_start` TEXT NOT NULL,
  `event_end` TEXT NOT NULL,
  `inactive` INTEGER NOT NULL default '0',
  `location_id` INT DEFAULT NULL,
  `event_room` VARCHAR(100) DEFAULT NULL,
  `primary_contact_person_id` INTEGER DEFAULT NULL,
  `secondary_contact_person_id` INTEGER DEFAULT NULL,
  -- Volunteer v2 (#9713, D9): optional owning volunteer ministry. The FOREIGN KEY is added
  -- further down, after volunteer_ministry_vmin is created — this table is declared long
  -- before it and MySQL will not accept a forward reference.
  `event_ministry_id` INTEGER DEFAULT NULL,
  `event_url` text,
  PRIMARY KEY  (`event_id`)
);

CREATE TABLE `event_attend` (
  `attend_id` INTEGER NOT NULL,
  `event_id` INT NOT NULL,
  `person_id` INTEGER NOT NULL,
  `checkin_date` TEXT default NULL,
  `checkin_id` INTEGER default NULL,
  `checkout_date` TEXT default NULL,
  `checkout_id` INTEGER default NULL,
  `import_batch_id` INTEGER DEFAULT NULL,
  PRIMARY KEY  (`attend_id`)
);

CREATE TABLE `volunteer_ministry_vmin` (
  `vmin_ID`               INTEGER               NOT NULL,
  `vmin_Name`             VARCHAR(100)          NOT NULL,
  `vmin_Description`      VARCHAR(255)                   DEFAULT NULL,
  `vmin_Active`           INTEGER   NOT NULL DEFAULT 1,
  `vmin_CreatedDate`      TEXT              NOT NULL,
  `vmin_CreatedBy_per_ID` INTEGER          DEFAULT NULL,
  `vmin_HelpWanted`       INTEGER            NOT NULL DEFAULT 0,
  `vmin_HelpWantedText`   text                           DEFAULT NULL,
  `vmin_SundaySchool`     INTEGER   NOT NULL DEFAULT 0,
  PRIMARY KEY (`vmin_ID`),
  CONSTRAINT `fk_vmin_created_by` FOREIGN KEY (`vmin_CreatedBy_per_ID`)
      REFERENCES `person_per` (`per_ID`) ON DELETE SET NULL
);

CREATE TABLE `volunteer_team_vtem` (
  `vtem_ID`          INTEGER             NOT NULL,
  `vtem_vmin_ID`     INTEGER             NOT NULL,
  `vtem_Name`        VARCHAR(100)        NOT NULL,
  `vtem_Description` VARCHAR(255)                 DEFAULT NULL,
  `vtem_Active`      INTEGER NOT NULL DEFAULT 1,
  -- D23: the Sunday School class this team staffs; qualifications write its Teacher role.
  `vtem_grp_ID`      INTEGER          DEFAULT NULL,
  PRIMARY KEY (`vtem_ID`),
  CONSTRAINT `fk_vtem_ministry` FOREIGN KEY (`vtem_vmin_ID`)
      REFERENCES `volunteer_ministry_vmin` (`vmin_ID`) ON DELETE CASCADE,
  CONSTRAINT `fk_vtem_class_group` FOREIGN KEY (`vtem_grp_ID`)
      REFERENCES `group_grp` (`grp_ID`) ON DELETE SET NULL
);

CREATE TABLE `volunteer_position_vpos` (
  `vpos_ID`          INTEGER             NOT NULL,
  `vpos_vmin_ID`     INTEGER             NOT NULL,
  `vpos_vtem_ID`     INTEGER             NOT NULL,
  `vpos_Name`        VARCHAR(100)        NOT NULL,
  `vpos_Description` VARCHAR(255)                 DEFAULT NULL,
  `vpos_Active`      INTEGER NOT NULL DEFAULT 1,
  `vpos_Recruiting`  INTEGER          NOT NULL DEFAULT 0,
  `vpos_SelfAssignable` INTEGER        NOT NULL DEFAULT 1,
  `vpos_Order`       INTEGER             NOT NULL DEFAULT 0,
  PRIMARY KEY (`vpos_ID`),
  CONSTRAINT `fk_vpos_ministry` FOREIGN KEY (`vpos_vmin_ID`)
      REFERENCES `volunteer_ministry_vmin` (`vmin_ID`) ON DELETE CASCADE,
  CONSTRAINT `fk_vpos_team` FOREIGN KEY (`vpos_vtem_ID`)
      REFERENCES `volunteer_team_vtem` (`vtem_ID`) ON DELETE CASCADE
);

CREATE TABLE `volunteer_schedule_vsch` (
  `vsch_ID`                INTEGER                                        NOT NULL,
  `vsch_vmin_ID`           INTEGER                                        NOT NULL,
  `vsch_vtem_ID`           INTEGER                                        NOT NULL,
  `vsch_Name`              VARCHAR(100)                                   NOT NULL,
  `vsch_LinkMode` TEXT CHECK (`vsch_LinkMode` IN ('event_type','class','ministry','event'))  NOT NULL,
  `vsch_event_type_id`     INTEGER                                                 DEFAULT NULL,
  `vsch_TitleFilter`       VARCHAR(255)                                            DEFAULT NULL,
  `vsch_grp_ID`            INTEGER                                   DEFAULT NULL,
  `vsch_event_id`          INTEGER                                                 DEFAULT NULL,
  `vsch_StartOffsetMinutes` INTEGER                                       NOT NULL DEFAULT 0,
  `vsch_EndOffsetMinutes`  INTEGER                                        NOT NULL DEFAULT 0,
  `vsch_WindowStart`       TEXT                                           NOT NULL,
  `vsch_WindowEnd`         TEXT                                                    DEFAULT NULL,
  `vsch_Active`            INTEGER                            NOT NULL DEFAULT 1,
  `vsch_OneOff`            INTEGER                            NOT NULL DEFAULT 0,
  PRIMARY KEY (`vsch_ID`),
  CONSTRAINT `fk_vsch_ministry` FOREIGN KEY (`vsch_vmin_ID`)
      REFERENCES `volunteer_ministry_vmin` (`vmin_ID`) ON DELETE CASCADE,
  CONSTRAINT `fk_vsch_team` FOREIGN KEY (`vsch_vtem_ID`)
      REFERENCES `volunteer_team_vtem` (`vtem_ID`) ON DELETE CASCADE,
  CONSTRAINT `fk_vsch_event_type` FOREIGN KEY (`vsch_event_type_id`)
      REFERENCES `event_types` (`type_id`) ON DELETE SET NULL,
  CONSTRAINT `fk_vsch_group` FOREIGN KEY (`vsch_grp_ID`)
      REFERENCES `group_grp` (`grp_ID`) ON DELETE SET NULL,
  CONSTRAINT `fk_vsch_event` FOREIGN KEY (`vsch_event_id`)
      REFERENCES `events_event` (`event_id`) ON DELETE SET NULL
);

CREATE TABLE `volunteer_occurrence_vocc` (
  `vocc_ID`             INTEGER                          NOT NULL,
  `vocc_vsch_ID`        INTEGER                          NOT NULL,
  `vocc_event_id`       INTEGER                                   DEFAULT NULL,
  `vocc_OccurrenceDate` TEXT                             NOT NULL,
  `vocc_Status` TEXT CHECK (`vocc_Status` IN ('scheduled','cancelled'))    NOT NULL DEFAULT 'scheduled',
  `vocc_Notes`          VARCHAR(255)                              DEFAULT NULL,
  `vocc_GeneratedDate`  TEXT                         NOT NULL,
  PRIMARY KEY (`vocc_ID`),
  CONSTRAINT `fk_vocc_schedule` FOREIGN KEY (`vocc_vsch_ID`)
      REFERENCES `volunteer_schedule_vsch` (`vsch_ID`) ON DELETE CASCADE,
  -- Nullable only so a deleted event leaves the service history behind (D20),
  -- VolunteerScheduleService sets it on every insert.
  CONSTRAINT `fk_vocc_event` FOREIGN KEY (`vocc_event_id`)
      REFERENCES `events_event` (`event_id`) ON DELETE SET NULL
);

CREATE TABLE `volunteer_assignment_vasg` (
  `vasg_ID`                INTEGER               NOT NULL,
  `vasg_vocc_ID`           INTEGER               NOT NULL,
  `vasg_vpos_ID`           INTEGER               NOT NULL,
  `vasg_per_ID`            INTEGER NOT NULL,
  `vasg_vreq_ID`           INTEGER                        DEFAULT NULL,
  `vasg_Status` TEXT CHECK (`vasg_Status` IN ('pending','accepted','declined','cancelled','substituted','completed'))
                                                 NOT NULL DEFAULT 'pending',
  `vasg_Source` TEXT CHECK (`vasg_Source` IN ('coordinator','self_signup','substitute'))
                                                 NOT NULL DEFAULT 'coordinator',
  `vasg_AssignedDate`      TEXT              NOT NULL,
  `vasg_AssignedBy_per_ID` INTEGER          DEFAULT NULL,
  `vasg_RespondedDate`     TEXT                       DEFAULT NULL,
  `vasg_Replaces_vasg_ID`  INTEGER                        DEFAULT NULL,
  `vasg_Notes`             VARCHAR(255)                   DEFAULT NULL,
  PRIMARY KEY (`vasg_ID`),
  CONSTRAINT `fk_vasg_occurrence` FOREIGN KEY (`vasg_vocc_ID`)
      REFERENCES `volunteer_occurrence_vocc` (`vocc_ID`) ON DELETE CASCADE,
  CONSTRAINT `fk_vasg_position` FOREIGN KEY (`vasg_vpos_ID`)
      REFERENCES `volunteer_position_vpos` (`vpos_ID`) ON DELETE RESTRICT,
  CONSTRAINT `fk_vasg_person` FOREIGN KEY (`vasg_per_ID`)
      REFERENCES `person_per` (`per_ID`) ON DELETE CASCADE,
  CONSTRAINT `fk_vasg_requirement` FOREIGN KEY (`vasg_vreq_ID`)
      REFERENCES `volunteer_requirement_vreq` (`vreq_ID`) ON DELETE SET NULL,
  CONSTRAINT `fk_vasg_assigned_by` FOREIGN KEY (`vasg_AssignedBy_per_ID`)
      REFERENCES `person_per` (`per_ID`) ON DELETE SET NULL,
  CONSTRAINT `fk_vasg_replaces` FOREIGN KEY (`vasg_Replaces_vasg_ID`)
      REFERENCES `volunteer_assignment_vasg` (`vasg_ID`) ON DELETE SET NULL
);

CREATE TABLE `volunteer_response_vrsp` (
  `vrsp_ID`           INTEGER               NOT NULL,
  `vrsp_vasg_ID`      INTEGER               NOT NULL,
  `vrsp_per_ID`       INTEGER NOT NULL,
  `vrsp_Response` TEXT CHECK (`vrsp_Response` IN ('accepted','declined','cancelled','substitute_proposed','substitute_approved','substitute_rejected','substitute_withdrawn'))
                                            NOT NULL,
  `vrsp_ResponseDate` TEXT              NOT NULL,
  `vrsp_Channel` TEXT CHECK (`vrsp_Channel` IN ('web','coordinator')) NOT NULL DEFAULT 'web',
  `vrsp_Comment`      VARCHAR(255)                   DEFAULT NULL,
  PRIMARY KEY (`vrsp_ID`),
  CONSTRAINT `fk_vrsp_assignment` FOREIGN KEY (`vrsp_vasg_ID`)
      REFERENCES `volunteer_assignment_vasg` (`vasg_ID`) ON DELETE CASCADE,
  CONSTRAINT `fk_vrsp_person` FOREIGN KEY (`vrsp_per_ID`)
      REFERENCES `person_per` (`per_ID`) ON DELETE CASCADE
);

CREATE TABLE `volunteer_requirement_vreq` (
  `vreq_ID`       INTEGER      NOT NULL,
  `vreq_vsch_ID`  INTEGER               DEFAULT NULL,
  `vreq_vocc_ID`  INTEGER               DEFAULT NULL,
  `vreq_vpos_ID`  INTEGER      NOT NULL,
  `vreq_MinCount` INTEGER      NOT NULL DEFAULT 1,
  `vreq_MaxCount` INTEGER               DEFAULT NULL,
  `vreq_Notes`    VARCHAR(255)          DEFAULT NULL,
  PRIMARY KEY (`vreq_ID`),
  CONSTRAINT `fk_vreq_schedule` FOREIGN KEY (`vreq_vsch_ID`)
      REFERENCES `volunteer_schedule_vsch` (`vsch_ID`) ON DELETE CASCADE,
  CONSTRAINT `fk_vreq_occurrence` FOREIGN KEY (`vreq_vocc_ID`)
      REFERENCES `volunteer_occurrence_vocc` (`vocc_ID`) ON DELETE CASCADE,
  CONSTRAINT `fk_vreq_position` FOREIGN KEY (`vreq_vpos_ID`)
      REFERENCES `volunteer_position_vpos` (`vpos_ID`) ON DELETE CASCADE,
  -- Exactly one parent: a template requirement belongs to a schedule, an
  -- override to an occurrence, never both and never neither. Enforced on
  -- MariaDB 10.2.1+ / MySQL 8.0.16+; parsed and ignored by MySQL 5.7.
  CONSTRAINT `vreq_one_parent_chk`
      CHECK ((`vreq_vsch_ID` IS NULL) <> (`vreq_vocc_ID` IS NULL))
);

CREATE TABLE `group_grp` (
  `grp_ID` INTEGER NOT NULL,
  `grp_Type` INTEGER NOT NULL default '0',
  `grp_RoleListID` INTEGER NOT NULL default '0',
  `grp_DefaultRole` INTEGER NOT NULL default '0',
  `grp_Name` VARCHAR(50) NOT NULL default '',
  `grp_Description` text,
  `grp_hasSpecialProps` BOOLEAN NOT NULL default 0,
  `grp_active` BOOLEAN NOT NULL default 1,
  `grp_include_email_export` BOOLEAN NOT NULL default 1,
  `grp_ministry_id` INTEGER default NULL,
  `import_batch_id` INTEGER DEFAULT NULL,
  PRIMARY KEY  (`grp_ID`)
);

CREATE TABLE `event_types` (
  `type_id` INTEGER NOT NULL,
  `type_name` VARCHAR(255) NOT NULL default '',
  `type_defstarttime` time NOT NULL default '00:00:00',
  `type_defrecurtype` TEXT CHECK (`type_defrecurtype` IN ('none','weekly','monthly','yearly')) NOT NULL default 'none',
  `type_defrecurDOW` TEXT CHECK (`type_defrecurDOW` IN ('Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday')) NOT NULL default 'Sunday',
  `type_defrecurDOM` char(2) NOT NULL default '0',
  `type_defrecurDOY` TEXT NOT NULL default '2000-01-01',
  `type_active` INTEGER NOT NULL default '1',
  `type_grpid` INTEGER DEFAULT NULL,

  PRIMARY KEY  (`type_id`)
);
